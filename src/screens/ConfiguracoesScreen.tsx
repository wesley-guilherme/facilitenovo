/**
 * TELA: ConfiguracoesScreen
 * 
 * FUNÇÃO:
 * Configurações do aplicativo para o consultor:
 * - Aviso de Visita (dias para próxima visita)
 * - Backup (compartilhar via share nativo)
 * - Restaurar Dados (navegar e selecionar arquivo de backup)
 * - Dados (informações de armazenamento local)
 */

import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  TextInput,
  Alert,
  StatusBar,
  ScrollView,
  Switch,
  ActivityIndicator,
  Dimensions,
  Keyboard,
  Platform,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useNavigation } from '@react-navigation/native';
import { DrawerNavigationProp } from '@react-navigation/drawer';
import { RootDrawerParamList } from '../types/navigation';
import { Directory, File, Paths } from 'expo-file-system';
import * as Sharing from 'expo-sharing';
import * as DocumentPicker from 'expo-document-picker';
import  { db } from '../database/initDatabase';

const { height: SCREEN_HEIGHT } = Dimensions.get('window');
const STATUS_BAR_HEIGHT = StatusBar.currentHeight || 0;

type ConfiguracoesScreenNavigationProp = DrawerNavigationProp<RootDrawerParamList, 'Configuracoes'>;

type PastaArquivoBackup = 'logos' | 'perfis' | 'assinaturas';

type CampoArquivoBackup = {
  tabela: string;
  campo: string;
  pasta: PastaArquivoBackup;
};

type ArquivoBackup = {
  pasta: PastaArquivoBackup;
  nome: string;
  base64: string;
};

// Dados das configurações
// Valores padrao usados quando ainda nao ha configuracao salva.
const CONFIG_INICIAL = {
  diasAviso: '30',
};

// Tabelas de cadastro incluidas mesmo sem historico de visitas.
const TABELAS_CADASTRO_BACKUP = [
  'empresas',
  'configuracoes',
  'textos_predefinidos',
  'consultor',
  'empresa_consultor',
] as const;

// Tabelas opcionais para backup completo com historico.
const TABELAS_HISTORICO_BACKUP = [
  'visitas',
  'assinaturas',
] as const;

// Lista completa usada para limpar/restaurar todas as tabelas conhecidas.
const TABELAS_BACKUP = [
  'empresas',
  'visitas',
  'assinaturas',
  'configuracoes',
  'textos_predefinidos',
  'consultor',
  'empresa_consultor',
] as const;

// Decide se o backup tera apenas cadastros ou tambem historico.
const obterTabelasBackup = (incluirHistorico: boolean) => [
  ...TABELAS_CADASTRO_BACKUP,
  ...(incluirHistorico ? TABELAS_HISTORICO_BACKUP : []),
];

const CAMPOS_ARQUIVOS_BACKUP: CampoArquivoBackup[] = [
  { tabela: 'empresas', campo: 'logo', pasta: 'logos' },
  { tabela: 'consultor', campo: 'foto', pasta: 'perfis' },
  { tabela: 'empresa_consultor', campo: 'logo_pequena', pasta: 'logos' },
  { tabela: 'empresa_consultor', campo: 'logo_media', pasta: 'logos' },
  { tabela: 'visitas', campo: 'assinatura', pasta: 'assinaturas' },
  { tabela: 'assinaturas', campo: 'assinatura', pasta: 'assinaturas' },
];

const documentoCancelado = (result: DocumentPicker.DocumentPickerResult) =>
  result.canceled || (result as any).type === 'cancel';

const uriArquivoLocal = (uri?: unknown): uri is string =>
  typeof uri === 'string' &&
  uri.trim() !== '' &&
  uri.startsWith('file://');

const obterNomeArquivoBackup = (uri: string, prefixo: string) => {
  const nomeOriginal = decodeURIComponent(
    uri.split('?')[0].split('/').pop() || `${prefixo}.jpg`
  );

  const nomeSeguro = nomeOriginal.replace(/[^a-zA-Z0-9._-]/g, '_');

  return nomeSeguro || `${prefixo}.jpg`;
};

const anexarArquivoAoBackup = async (
  arquivos: Record<string, ArquivoBackup>,
  uri: string,
  pasta: PastaArquivoBackup
) => {
  if (arquivos[uri]) {
    return;
  }

  try {
    const arquivo = new File(uri);

    if (!arquivo.exists) {
      return;
    }

    arquivos[uri] = {
      pasta,
      nome: obterNomeArquivoBackup(uri, pasta),
      base64: await arquivo.base64(),
    };
  } catch (error) {
    console.warn('Nao foi possivel adicionar arquivo ao backup:', error);
  }
};

const anexarArquivosLocaisAoBackup = async (backupData: any) => {
  const arquivos: Record<string, ArquivoBackup> = {};

  for (const { tabela, campo, pasta } of CAMPOS_ARQUIVOS_BACKUP) {
    const registros = backupData[tabela];

    if (!Array.isArray(registros)) {
      continue;
    }

    for (const registro of registros as Record<string, unknown>[]) {
      const uri = registro[campo];

      if (uriArquivoLocal(uri)) {
        await anexarArquivoAoBackup(arquivos, uri, pasta);
      }
    }
  }

  backupData.__arquivos = arquivos;
};

const restaurarArquivosDoBackup = async (backupData: any) => {
  const arquivos = backupData.__arquivos;
  const mapaUris: Record<string, string> = {};

  if (!arquivos || typeof arquivos !== 'object') {
    return mapaUris;
  }

  for (const [uriOriginal, arquivoBackup] of Object.entries(arquivos) as [string, ArquivoBackup][]) {
    try {
      if (!arquivoBackup?.base64 || !arquivoBackup?.pasta) {
        continue;
      }

      const pasta = new Directory(Paths.document, arquivoBackup.pasta);

      if (!pasta.exists) {
        pasta.create({ intermediates: true });
      }

      const nomeBase = obterNomeArquivoBackup(
        arquivoBackup.nome || uriOriginal,
        arquivoBackup.pasta
      );
      const destino = new File(
        pasta,
        `backup_${Date.now()}_${Math.random().toString(36).slice(2, 8)}_${nomeBase}`
      );

      destino.write(arquivoBackup.base64, {
        encoding: 'base64',
      });

      mapaUris[uriOriginal] = destino.uri;
    } catch (error) {
      console.warn('Nao foi possivel restaurar arquivo do backup:', error);
    }
  }

  return mapaUris;
};

const aplicarUrisRestauradas = (
  backupData: any,
  mapaUris: Record<string, string>
) => {
  for (const { tabela, campo } of CAMPOS_ARQUIVOS_BACKUP) {
    const registros = backupData[tabela];

    if (!Array.isArray(registros)) {
      continue;
    }

    for (const registro of registros as Record<string, unknown>[]) {
      const uri = registro[campo];

      if (typeof uri === 'string' && mapaUris[uri]) {
        registro[campo] = mapaUris[uri];
      }
    }
  }
};

// Insere um registro restaurado usando colunas dinamicas e parametros.
const inserirRegistroBackup = async (
  tabela: string,
  item: Record<string, unknown>
) => {
  const colunas = Object.keys(item);

  if (colunas.length === 0) {
    return;
  }

  const placeholders = colunas.map(() => '?').join(', ');
  const valores = colunas.map((coluna) => item[coluna] ?? null);

  await db.runAsync(
    `INSERT INTO ${tabela} (${colunas.join(', ')}) VALUES (${placeholders})`,
    valores
  );
};

export default function ConfiguracoesScreen() {
  const navigation = useNavigation<ConfiguracoesScreenNavigationProp>();  
  const [diasAviso, setDiasAviso] = useState(CONFIG_INICIAL.diasAviso);
  const [incluirHistoricoBackup, setIncluirHistoricoBackup] = useState(true);
  const [loading, setLoading] = useState(false);
  const [quantidadeFormularios, setQuantidadeFormularios] = useState(0);
  const [tamanhoBanco, setTamanhoBanco] = useState('0 KB');

  // Carregar informações dos dados
  // Carrega configuracoes e estatisticas ao abrir a tela.
  useEffect(() => {
    carregarConfiguracoes();
    carregarInfoDados();
  }, []);

  // Busca dias de aviso salvos no banco.
  const carregarConfiguracoes = async () => {
    try {
      const config = await db.getFirstAsync<{ valor: string }>(
        'SELECT valor FROM configuracoes WHERE chave = ?',
        ['dias_aviso']
      );

      if (config?.valor) {
        setDiasAviso(config.valor);
      }
    } catch (error) {
    }
  };

 const carregarInfoDados = async () => {
  try {
    // Tentar contar formulários salvos - se a tabela não existir, retorna 0
    let total = 0;
    try {
      const result = await db.getAllAsync(
        "SELECT COUNT(*) as total FROM visitas WHERE status <> 'RASCUNHO'"
      );
      total = (result as any[])[0]?.total || 0;
    } catch (tableError) {
      // Tabela ainda não existe - ignorar
      total = 0;
    }
    setQuantidadeFormularios(total);
    
    // Verificar tamanho do banco (apenas se o arquivo existe)
    const dbPath = `${Paths.document.uri}SQLite/facilite.db`;
    const dbFile = new File(dbPath);
    
    if (dbFile.exists) {
      const info = await dbFile.info();
      if (info.size) {
        const tamanhoKB = (info.size / 1024).toFixed(1);
        setTamanhoBanco(`${tamanhoKB} KB`);
      } else {
        setTamanhoBanco('0 KB');
      }
    } else {
      setTamanhoBanco('0 KB');
    }
  } catch (error) {
    console.error('Erro ao carregar informações:', error);
    setQuantidadeFormularios(0);
    setTamanhoBanco('0 KB');
  }
};

  const handleVoltar = () => {
    navigation.goBack();
  };

  const handleSalvar = async () => {
    const dias = parseInt(diasAviso, 10);
    if (isNaN(dias) || dias <= 0) {
      Alert.alert('Erro', 'Digite um número válido de dias');
      return;
    }

    try {
      await db.runAsync(
        `INSERT OR REPLACE INTO configuracoes
          (chave, valor, updated_at)
         VALUES (?, ?, ?)`,
        [
          'dias_aviso',
          String(dias),
          new Date().toISOString(),
        ]
      );
      setDiasAviso(String(dias));
      Alert.alert('Sucesso', 'Configurações salvas com sucesso!');
    } catch (error) {
      console.error('Erro ao salvar configurações:', error);
      Alert.alert('Erro', 'Não foi possível salvar as configurações');
    }
  };

  // ==================== BACKUP ====================
  const fazerBackup = async () => {
    setLoading(true);
    try {
      // 1. Buscar todos os dados do SQLite
      const backupData: any = {};
      const tabelasBackup = obterTabelasBackup(incluirHistoricoBackup);
      backupData.__metadata = {
        app: 'Facilite',
        versao: 1,
        gerado_em: new Date().toISOString(),
        incluir_historico: incluirHistoricoBackup,
        tabelas: tabelasBackup,
      };
      
      for (const tabela of tabelasBackup) {
        try {
          const dados = await db.getAllAsync(`SELECT * FROM ${tabela}`);
          backupData[tabela] = dados;
        } catch (error) {
          backupData[tabela] = [];
        }
      }

      await anexarArquivosLocaisAoBackup(backupData);
      
      // 2. Criar arquivo JSON com os dados
      const jsonString = JSON.stringify(backupData, null, 2);
      const backupPath = `${Paths.cache.uri}backup_facilite_${Date.now()}.json`;
      const backupFile = new File(backupPath);
      
      await backupFile.write(jsonString);
      
      // 3. Verificar se o compartilhamento está disponível
      const isAvailable = await Sharing.isAvailableAsync();
      if (!isAvailable) {
        Alert.alert('Erro', 'Compartilhamento não disponível neste dispositivo');
        return;
      }
      
      // 4. Compartilhar o arquivo. O Expo nao informa se o usuario salvou ou cancelou.
      await Sharing.shareAsync(backupPath, {
        mimeType: 'application/json',
        dialogTitle: 'Salvar Backup - FACILITE',
        UTI: 'public.json',
      });
      
      // 5. Limpar arquivo temporário
      await backupFile.delete();
      
      
    } catch (error) {
      console.error('Erro ao fazer backup:', error);
      Alert.alert('Erro', 'Não foi possível fazer o backup');
    } finally {
      setLoading(false);
    }
  };

  // ==================== RESTAURAR DADOS ====================
  const restaurarBackup = async () => {
    setLoading(true);
    try {
      // 1. Abrir seletor de arquivos
      const result = await DocumentPicker.getDocumentAsync({
        type: 'application/json',
        copyToCacheDirectory: true,
      });
      
      if (documentoCancelado(result)) {
        setLoading(false);
        return;
      }
      
      const arquivoSelecionado = result.assets?.[0];

      if (!arquivoSelecionado) {
        setLoading(false);
        return;
      }
      
      // 2. Ler o conteúdo do arquivo
      const arquivo = new File(arquivoSelecionado.uri);
      const conteudo = await arquivo.text();
      const backupData = JSON.parse(conteudo);
      
      // 3. Confirmar restauração
      Alert.alert(
        'Restaurar Backup',
        'Esta ação substituirá todos os dados atuais. Tem certeza?',
        [
          { text: 'Cancelar', style: 'cancel', onPress: () => setLoading(false) },
          {
            text: 'Restaurar',
            style: 'destructive',
            onPress: async () => {
              try {
                const mapaUrisRestauradas = await restaurarArquivosDoBackup(backupData);
                aplicarUrisRestauradas(backupData, mapaUrisRestauradas);

                await db.execAsync('PRAGMA foreign_keys = OFF');
                await db.execAsync('BEGIN TRANSACTION');

                try {
                  // 4. Restaurar cada tabela
                  for (const tabela of [...TABELAS_BACKUP].reverse()) {
                    await db.execAsync(`DELETE FROM ${tabela}`);
                  }

                  for (const tabela of TABELAS_BACKUP) {
                    const dados = backupData[tabela];

                    if (!Array.isArray(dados)) {
                      continue;
                    }

                    for (const item of dados as Record<string, unknown>[]) {
                      await inserirRegistroBackup(tabela, item);
                    }
                  }

                  await db.execAsync('COMMIT');
                } catch (error) {
                  await db.execAsync('ROLLBACK');
                  throw error;
                } finally {
                  await db.execAsync('PRAGMA foreign_keys = ON');
                }
                
                await carregarInfoDados();
                Alert.alert('Sucesso', 'Dados restaurados com sucesso!');
              } catch (restoreError) {
                console.error('Erro na restauração:', restoreError);
                Alert.alert('Erro', 'Falha ao restaurar os dados');
              } finally {
                setLoading(false);
              }
            },
          },
        ]
      );
      
    } catch (error) {
      console.error('Erro ao restaurar backup:', error);
      Alert.alert('Erro', 'Não foi possível ler o arquivo de backup');
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#F8F9FC" />
      
      <View style={[styles.header, { paddingTop: STATUS_BAR_HEIGHT + 8 }]}>
        <TouchableOpacity onPress={handleVoltar} style={styles.backButton}>
          <Text style={styles.backIcon}>←</Text>
        </TouchableOpacity>
        <Text style={styles.headerTitle}>Configurações</Text>
        <TouchableOpacity onPress={handleSalvar} style={styles.saveButton}>
          <Text style={styles.saveText}>Salvar</Text>
        </TouchableOpacity>
      </View>

      <ScrollView 
        showsVerticalScrollIndicator={false}
        contentContainerStyle={styles.scrollContent}
      >
        {/* Seção: Aviso de Visita */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>📅 Aviso de Visita</Text>
          <Text style={styles.sectionDescription}>
            Número de dias para lembrar o consultor de visitar a empresa novamente
          </Text>
          
          <View style={styles.field}>
            <Text style={styles.label}>Dias para aviso</Text>
            <TextInput
              style={styles.input}
              placeholder="Ex: 30"
              placeholderTextColor="#ADB5BD"
              keyboardType="numeric"
              value={diasAviso}
              onChangeText={setDiasAviso}
              returnKeyType="done"
              onSubmitEditing={Keyboard.dismiss}
            />
            <Text style={styles.helperText}>
              Avisará após {diasAviso || '30'} dias da última visita
            </Text>
          </View>

        </View>

        {/* Seção: Backup */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>💾 Backup</Text>
          <Text style={styles.sectionDescription}>
            Exporte seus dados para fazer backup. O arquivo será gerado e você escolhe onde salvar.
          </Text>

          <View style={[styles.switchContainer, styles.backupSwitchContainer]}>
            <View style={styles.switchTextContainer}>
              <Text style={styles.switchLabel}>Incluir histórico de visitas</Text>
              <Text style={styles.switchDescription}>
                Leva visitas salvas e assinaturas no arquivo de backup
              </Text>
            </View>
            <Switch
              value={incluirHistoricoBackup}
              onValueChange={setIncluirHistoricoBackup}
              style={styles.backupSwitch}
              trackColor={{ false: '#E9ECEF', true: '#2463EB' }}
              thumbColor="#FFFFFF"
            />
          </View>
          
          <TouchableOpacity 
            style={styles.backupButton} 
            onPress={fazerBackup}
            disabled={loading}
          >
            {loading ? (
              <ActivityIndicator size="small" color="#FFFFFF" />
            ) : (
              <>
                <Text style={styles.backupButtonIcon}>📤</Text>
                <Text style={styles.backupButtonText}>Fazer Backup Agora</Text>
              </>
            )}
          </TouchableOpacity>
        </View>

        {/* Seção: Restaurar Dados */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>🔄 Restaurar Dados</Text>
          <Text style={styles.sectionDescription}>
            Selecione um arquivo de backup para restaurar seus dados.
          </Text>
          
          <TouchableOpacity 
            style={styles.restoreButton} 
            onPress={restaurarBackup}
            disabled={loading}
          >
            {loading ? (
              <ActivityIndicator size="small" color="#2463EB" />
            ) : (
              <>
                <Text style={styles.restoreButtonIcon}>📂</Text>
                <Text style={styles.restoreButtonText}>Selecionar Backup</Text>
              </>
            )}
          </TouchableOpacity>
          
          <Text style={styles.notaText}>
            * O backup deve ser um arquivo JSON gerado pelo próprio aplicativo
          </Text>
        </View>

        {/* Seção: Dados */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>🗄️ Dados</Text>
          
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Formulários armazenados</Text>
            <Text style={styles.infoValue}>{quantidadeFormularios}</Text>
          </View>
          
          <View style={styles.infoItem}>
            <Text style={styles.infoLabel}>Tamanho do banco de dados</Text>
            <Text style={styles.infoValue}>{tamanhoBanco}</Text>
          </View>
          
          <Text style={styles.notaText}>
            Os dados ficam armazenados localmente no seu dispositivo.
          </Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F8F9FC',
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    paddingHorizontal: 16,
    paddingBottom: 12,
    backgroundColor: '#F8F9FC',
    borderBottomWidth: 1,
    borderBottomColor: '#E9ECEF',
  },
  backButton: {
    padding: 8,
    width: 44,
  },
  backIcon: {
    fontSize: 32,
    color: '#1A1A1A',
  },
  headerTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#1A1A1A',
  },
  saveButton: {
    padding: 8,
  },
  saveText: {
    fontSize: 16,
    color: '#2463EB',
    fontWeight: '600',
  },
  scrollContent: {
    paddingHorizontal: 16,
    paddingBottom: 40,
  },
  section: {
    marginBottom: 24,
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    padding: 16,
    borderWidth: 1,
    borderColor: '#E9ECEF',
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.05,
    shadowRadius: 8,
    elevation: 2,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#1A1A1A',
    marginBottom: 8,
  },
  sectionDescription: {
    fontSize: 13,
    color: '#6C757D',
    marginBottom: 16,
    lineHeight: 18,
  },
  field: {
    marginBottom: 16,
  },
  label: {
    fontSize: 14,
    fontWeight: '500',
    color: '#1A1A1A',
    marginBottom: 6,
  },
  input: {
    backgroundColor: '#F8F9FC',
    borderRadius: 10,
    borderWidth: 1,
    borderColor: '#E9ECEF',
    paddingHorizontal: 14,
    paddingVertical: 10,
    fontSize: 15,
    color: '#1A1A1A',
  },
  helperText: {
    fontSize: 11,
    color: '#ADB5BD',
    marginTop: 4,
  },
  switchContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    backgroundColor: '#F8F9FC',
    borderRadius: 10,
    borderWidth: 1,
    borderColor: '#E9ECEF',
    paddingHorizontal: 14,
    paddingVertical: 10,
    marginTop: 8,
  },
  backupSwitchContainer: {
    overflow: 'hidden',
  },
  switchLabel: {
    fontSize: 15,
    color: '#1A1A1A',
    flexShrink: 1,
  },
  switchTextContainer: {
    flex: 1,
    paddingRight: 8,
    minWidth: 0,
  },
  switchDescription: {
    fontSize: 11,
    color: '#6C757D',
    marginTop: 2,
    lineHeight: 15,
  },
  backupSwitch: {
    flexShrink: 0,
    transform: [{ scaleX: 0.82 }, { scaleY: 0.82 }],
  },
  backupButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#2463EB',
    borderRadius: 10,
    paddingVertical: 12,
    marginTop: 8,
  },
  backupButtonIcon: {
    fontSize: 18,
    color: '#FFFFFF',
    marginRight: 8,
  },
  backupButtonText: {
    fontSize: 16,
    fontWeight: '600',
    color: '#FFFFFF',
  },
  restoreButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#F8F9FC',
    borderRadius: 10,
    paddingVertical: 12,
    marginTop: 8,
    borderWidth: 1,
    borderColor: '#2463EB',
  },
  restoreButtonIcon: {
    fontSize: 18,
    color: '#2463EB',
    marginRight: 8,
  },
  restoreButtonText: {
    fontSize: 16,
    fontWeight: '600',
    color: '#2463EB',
  },
  infoItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    paddingVertical: 12,
    borderBottomWidth: 1,
    borderBottomColor: '#E9ECEF',
  },
  infoLabel: {
    fontSize: 14,
    color: '#6C757D',
  },
  infoValue: {
    fontSize: 14,
    fontWeight: '500',
    color: '#1A1A1A',
  },
  notaText: {
    fontSize: 11,
    color: '#ADB5BD',
    marginTop: 12,
    lineHeight: 16,
  },
});
