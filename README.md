<div align="center">
  <img src="./assets/logo_facilite.png" alt="Logotipo do Facilite" width="220" />

  <h1>Facilite</h1>

  <p>
    Aplicativo para organizar visitas técnicas e comerciais, desde o cadastro do cliente
    até a assinatura do atendimento e a geração de relatórios.
  </p>

  <p>
    <img src="https://img.shields.io/badge/React_Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native" />
    <img src="https://img.shields.io/badge/Expo-000020?style=for-the-badge&logo=expo&logoColor=white" alt="Expo" />
    <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
    <img src="https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  </p>
</div>

---

## Sobre o projeto

O **Facilite** centraliza a rotina de consultores que realizam atendimentos em campo. O aplicativo permite manter os dados do consultor e das empresas atendidas, registrar cada visita, coletar a assinatura do cliente e consultar o histórico por meio de relatórios.

Os dados são armazenados localmente com SQLite, e o próprio aplicativo oferece recursos para exportar e restaurar backups.

## Principais recursos

- cadastro do perfil do consultor e de sua empresa;
- cadastro, edição e pesquisa de empresas clientes;
- registro de visitas com protocolo, solicitante, data, horários e descrição;
- textos predefinidos para agilizar o preenchimento de atendimentos recorrentes;
- coleta e confirmação da assinatura do cliente;
- relatórios de clientes por rota, visitas por período e frequência de atendimento;
- avisos configuráveis para lembrar quando uma empresa deve ser visitada novamente;
- backup e restauração dos dados, incluindo o histórico de visitas e assinaturas.

## Fluxo de atendimento

1. Configure o perfil do consultor e os dados da empresa responsável.
2. Cadastre as empresas que serão atendidas.
3. Selecione um cliente e preencha o formulário da visita.
4. Colete a assinatura do responsável pelo atendimento.
5. Salve a visita e acompanhe o histórico pelos relatórios.

## Telas do aplicativo

<table>
  <tr>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/01_inicio.png" alt="Tela inicial do Facilite" />
      <br />
      <sub><b>Início</b> — acesso rápido às principais rotinas.</sub>
    </td>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/06_empresas_cadastradas.png" alt="Empresas cadastradas no Facilite" />
      <br />
      <sub><b>Empresas</b> — pesquisa e gestão dos clientes.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/08_formulario_visita.png" alt="Formulário de visita do Facilite" />
      <br />
      <sub><b>Formulário de visita</b> — registro completo do atendimento.</sub>
    </td>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/09_assinatura.png" alt="Coleta de assinatura no Facilite" />
      <br />
      <sub><b>Assinatura</b> — confirmação do atendimento pelo cliente.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/11_relatorios.png" alt="Relatórios disponíveis no Facilite" />
      <br />
      <sub><b>Relatórios</b> — acompanhamento das visitas e da carteira.</sub>
    </td>
    <td align="center" width="50%">
      <img src="./documentacao_facilite/capturas/18_configuracoes.png" alt="Configurações e backup do Facilite" />
      <br />
      <sub><b>Configurações</b> — avisos, backup e restauração.</sub>
    </td>
  </tr>
</table>

## Tecnologias

- **React Native** e **React 19** para a interface;
- **Expo 54** para desenvolvimento e execução multiplataforma;
- **TypeScript** para tipagem e manutenção do código;
- **React Navigation** para a navegação em menu lateral;
- **Expo SQLite** para persistência local;
- **React Native Signature Canvas** para coleta de assinaturas;
- **Expo Print** e **Expo Sharing** para geração e compartilhamento de documentos.

## Estrutura do projeto

```text
Facilitenovo/
├── assets/                         # Logos, ícones e imagens da aplicação
├── documentacao_facilite/          # Manual e capturas de tela
├── src/
│   ├── components/                 # Componentes reutilizáveis
│   ├── contexts/                   # Contextos do consultor e da empresa
│   ├── database/                   # Inicialização e repositórios SQLite
│   ├── screens/                    # Telas do aplicativo
│   ├── services/                   # Relatórios, imagens e avisos
│   ├── types/                      # Tipos de navegação
│   └── utils/                      # Formatação e validação
├── App.tsx                         # Navegação e composição principal
└── package.json                    # Dependências e scripts
```

## Como executar

### Pré-requisitos

- [Node.js](https://nodejs.org/) em versão LTS;
- npm;
- para executar em um dispositivo físico, o aplicativo [Expo Go](https://expo.dev/go).

### Instalação

```bash
git clone https://github.com/wesley-guilherme/facilitenovo.git
cd Facilitenovo
npm install
npm start
```

Após iniciar o Expo, use o QR Code exibido no terminal ou escolha uma das opções de execução disponíveis.

### Comandos disponíveis

```bash
npm start          # inicia o servidor de desenvolvimento na rede local
npm run android    # abre o projeto no Android
npm run ios        # abre o projeto no iOS
npm run web        # abre a versão web
npm run start:tunnel # inicia o Expo por túnel
```

## Documentação

Consulte o [Manual do Usuário do Facilite](./output/pdf/Manual_do_Usuario_Facilite.pdf) para conhecer o passo a passo completo de configuração, cadastro e registro de visitas.

---

<div align="center">
  <sub>Desenvolvido para tornar a rotina de visitas mais simples, organizada e rastreável.</sub>
</div>
