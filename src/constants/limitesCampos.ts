/**
 * CONSTANTE: LIMITES_CAMPOS
 *
 * FUNCAO:
 * Centraliza os tamanhos maximos usados nos campos do app para manter
 * validacoes e inputs com o mesmo limite.
 */

// Limites compartilhados entre telas, validadores e componentes de formulario.
export const LIMITES_CAMPOS = {
  codigoReferencia: 10,
  nomeFantasia: 60,
  proprietario: 60,
  nomeConsultor: 60,
  cidade: 40,
  estado: 2,
  endereco: 80,
  numero: 10,
  email: 80,
  celularFormatado: 15,
  telefoneFormatado: 14,
  rota: 40,
  solicitante: 60,
  protocoloAtendimento: 40,
  mensagemFormulario: 400,
  textoPredefinido: 300,
  descricaoAtendimento: 2000,
} as const;
