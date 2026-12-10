
<div align="center">

  <img src="./documentacao_facilite/demonstracao/logo-readme.png" alt="Logotipo do Facilite" width="180" />

  <h1>Facilite</h1>

  <p><strong>Gestão inteligente de atendimentos presenciais</strong></p>

  <p>
    Registro de visitas, coleta de assinaturas, gestão de clientes
    e geração de documentos em uma única aplicação.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Status-Production-238636?style=flat-square" alt="Status" />
    <img src="https://img.shields.io/badge/Version-1.0.3-2563EB?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Platform-Mobile_Web-555555?style=flat-square" alt="Platform" />
  </p>

  <p>
    <img src="https://img.shields.io/badge/React_Native-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React Native" />
    <img src="https://img.shields.io/badge/Expo-000020?style=flat-square&logo=expo&logoColor=white" alt="Expo" />
    <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
    <img src="https://img.shields.io/badge/SQLite-07405E?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite" />
  </p>

     
<p>
  <a href="https://github.com/wesley-guilherme/facilitenovo/releases/download/v1.0.3/Facilite-v1.0.3.apk">
    <img src="https://img.shields.io/badge/Download-APK-238636?style=for-the-badge&logo=android&logoColor=white" alt="Download APK Android" />
  </a>
</p>

<p>
  <sub>
    Versão 1.0.3 · 81,32 MiB ·
    <a href="https://github.com/wesley-guilherme/facilitenovo/releases/tag/v1.0.3">Release Notes</a>
  </sub>
</p>


  <p>
    <a href="#demonstração">Demonstração</a> ·
    <a href="#principais-funcionalidades">Funcionalidades</a> ·
    <a href="#arquitetura">Arquitetura</a> ·
    <a href="#como-executar">Instalação</a> ·
    <a href="#documentação">Documentação</a>
  </p>

</div>

---

## Sobre o projeto

O **Facilite** é uma aplicação desenvolvida para otimizar
a rotina de consultores de suporte in loco que realizam
atendimentos presenciais em empresas clientes.

A solução centraliza o cadastro de empresas, o registro
de visitas, a coleta de assinaturas, a geração de
documentos e o acompanhamento da frequência dos
atendimentos.

Ao finalizar sua rota, o consultor pode compartilhar
todos os formulários do dia em um único arquivo,
reduzindo atividades operacionais e retrabalho.

A aplicação utiliza processamento e armazenamento
local, sem depender de uma API remota própria.


## Demonstração

Conheça o Facilite em funcionamento por meio de uma demonstração prática da aplicação.

<div align="center">

  <a href="./documentacao_facilite/demonstracao/facilite-demo.mp4">
    <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%2811%29.jpeg" alt="Demonstração do Facilite" width="160" />
  </a>

  <p>
    <a href="./documentacao_facilite/demonstracao/facilite-demo.mp4">
      <strong>▶ Assistir ao vídeo demonstrativo</strong>
    </a>
  </p>

</div>


### Interfaces da aplicação

<table>
  <tr>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%286%29.jpeg" alt="Tela inicial" width="220" />
      <br />
      <sub><b>Tela inicial</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%2813%29.jpeg" alt="Gestão de clientes" width="220" />
      <br />
      <sub><b>Gestão de clientes</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%283%29.jpeg" alt="Registro de visitas" width="220" />
      <br />
      <sub><b>Registro de visitas</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%285%29.jpeg" alt="Coleta de assinatura" width="220" />
      <br />
      <sub><b>Coleta de assinatura</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%282%29.jpeg" alt="Documento gerado" width="220" />
      <br />
      <sub><b>Documento gerado</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="./documentacao_facilite/demonstracao/capturas/screen_facilite%20%284%29.jpeg" alt="Relatórios" width="220" />
      <br />
      <sub><b>Relatórios gerenciais</b></sub>
    </td>
  </tr>
</table>

[Visualizar todas as 19 capturas de tela](./documentacao_facilite/demonstracao/capturas/)

## Principais funcionalidades

### Gestão de clientes

- Cadastro do perfil do consultor.
- Cadastro da empresa do consultor.
- Cadastro, edição e pesquisa de empresas clientes.
- Histórico de atendimentos por empresa.

### Registro de atendimentos

- Registro de protocolo, solicitante, data e horários.
- Descrição dos serviços realizados.
- Textos predefinidos para agilizar o preenchimento.
- Coleta e confirmação da assinatura na tela.

### Gestão de documentos

- Pré-visualização do formulário assinado.
- Personalização com logotipo e marca d'água.
- Exportação de formulários em PDF e PNG.
- Compartilhamento individual de documentos.
- Compartilhamento de visitas por data em arquivo ZIP.

### Monitoramento e relatórios

- Avisos configuráveis de prazo de revisita.
- Identificação de clientes com visitas atrasadas.
- Relatórios de clientes por rota.
- Relatórios de visitas por período.
- Identificação de clientes sem visitas recentes.
- Relatórios de frequência de atendimento.

### Gerenciamento de dados

- Armazenamento local com SQLite.
- Backup e restauração por arquivo.
- Inclusão opcional do histórico de visitas e assinaturas.

## Fluxo de atendimento

1. Configure o perfil do consultor e sua empresa.
2. Cadastre as empresas clientes.
3. Selecione o cliente e registre a visita.
4. Colete a assinatura do responsável.
5. Gere o formulário do atendimento.
6. Compartilhe individualmente ou em lote.
7. Acompanhe o histórico e os prazos de revisita.

## Arquitetura

O Facilite utiliza uma arquitetura baseada em
processamento local, separando a interface, os
serviços de negócio, a persistência de dados e
o gerenciamento de documentos.

```mermaid
flowchart TD
    A["Interface React Native / Expo"] --> B["Serviços TypeScript"]
    B --> C["Repositórios"]
    B --> D["Serviços de documentos"]
    C --> E["Expo SQLite"]
    E --> F[("facilite.db")]
    D --> G["Expo Print / FileSystem / JSZip"]
    G --> H["PDF / PNG / ZIP"]
    H --> I["Compartilhamento"]
```

### Decisões arquiteturais

- Processamento da lógica de negócio no aplicativo.
- Persistência local utilizando SQLite.
- Separação entre serviços e repositórios.
- Componentes reutilizáveis.
- Geração e compartilhamento integrado de documentos.
- Redução da dependência de serviços remotos.
- Backup e restauração por arquivo.

## Stack tecnológica

| Tecnologia | Aplicação |
| --- | --- |
| TypeScript / TSX | Desenvolvimento e tipagem |
| React 19 | Interface e componentes |
| React Native 0.81 | Desenvolvimento mobile |
| Expo SDK 54 | Desenvolvimento multiplataforma |
| React Native Web | Versão para navegador |
| React Navigation | Navegação da aplicação |
| Expo SQLite | Persistência local |
| React Native Signature Canvas | Coleta de assinaturas |
| Expo Print | Geração de documentos |
| Expo Sharing | Compartilhamento |
| Expo FileSystem | Gerenciamento de arquivos |
| JSZip | Compactação de documentos |

## Banco de dados

A aplicação utiliza o banco SQLite local `facilite.db`,
integrado por meio do Expo SQLite.

São armazenados:

- Empresas clientes.
- Registros de visitas.
- Registros de assinaturas.
- Perfil do consultor.
- Empresa do consultor.
- Configurações da aplicação.
- Textos predefinidos.

## Estrutura do projeto

```text
facilitenovo/
├── assets/
├── documentacao_facilite/
│   ├── capturas/
│   ├── demonstracao/
│   │   ├── capturas/
│   │   └── facilite-demo.mp4
│   ├── build_manual.py
│   ├── Manual_do_Usuario_Facilite.docx
│   └── Manual_do_Usuario_Facilite.pdf
├── src/
│   ├── components/
│   ├── contexts/
│   ├── database/
│   ├── screens/
│   ├── services/
│   ├── types/
│   └── utils/
├── App.tsx
├── app.json
├── package.json
└── README.md
```

## Como executar

### Pré-requisitos

- [Node.js](https://nodejs.org/) em versão compatível com o Expo SDK 54.
- npm.
- [Expo Go](https://expo.dev/go) compatível com o SDK
  ou ambiente de desenvolvimento nativo.

### Instalação

```bash
git clone https://github.com/wesley-guilherme/facilitenovo.git
cd facilitenovo
npm install
npm start
```

Após iniciar o Expo, utilize o QR Code exibido
no terminal ou escolha uma das opções de execução
disponíveis.

### Comandos disponíveis

```bash
npm start
npm run android
npm run ios
npm run web
npm run start:tunnel
```

## Documentação

O projeto possui um manual do usuário com orientações
sobre configuração, cadastro de empresas, registro
de visitas e utilização das funcionalidades.

- [Manual do usuário — PDF](./documentacao_facilite/Manual_do_Usuario_Facilite.pdf)
- [Manual do usuário — Word](./documentacao_facilite/Manual_do_Usuario_Facilite.docx)
- [Galeria de demonstração](./documentacao_facilite/demonstracao/capturas/)

## Status do projeto

| Informação | Status |
| --- | --- |
| Ambiente | Produção |
| Versão | 1.0.3 |
| Plataforma | Mobile e Web |
| Arquitetura | Processamento local |
| Banco de dados | SQLite |

## Autor

**Wesley Santos Guilherme**

Desenvolvimento de software e aplicações web e mobile.

[GitHub](https://github.com/wesley-guilherme)

---

<div align="center">
  <sub>
    Desenvolvido para tornar a rotina de visitas
    mais simples, organizada e rastreável.
  </sub>
</div>
