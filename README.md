<div align="center">
  <img src="./soundgraph_01_visao_geral.gif" alt="Soundgraph - Recomendação Neo4j" width="100%" />

  <br><br>

  <img src="https://img.shields.io/badge/Neo4j-5.x-008CC1?style=flat-square&logo=neo4j&logoColor=white" alt="Neo4j 5" />
  <img src="https://img.shields.io/badge/Cypher-Query%20Language-4581C3?style=flat-square" alt="Cypher" />
  <img src="https://img.shields.io/badge/Python-IA-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python & IA" />
  <img src="https://img.shields.io/badge/DIO-Projeto%20de%20Dados-7B61FF?style=flat-square" alt="DIO" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat-square" alt="Licença MIT" />
</div>
  
  <br><br>

  <h1>🎧 SoundGraph — Recomendação de músicas com Neo4j</h1>
  <p><b>AI Engineer | Especialista em Governança 4.0 e Qualidade | Engenheiro Químico</b></p>
  <p>Projeto prático da DIO para modelar preferências musicais e descobrir recomendações usando banco de dados em grafos.</p>
</div>

## 📌 Visão Geral

O SoundGraph representa usuários, músicas, artistas, gêneros e interações em um grafo. A recomendação parte de um princípio simples e explicável: **usuários com gostos semelhantes ajudam a encontrar músicas que ainda não foram ouvidas**.

> Projeto autoral inspirado na organização dos exemplos públicos de [`neo4j-graph-examples`](https://github.com/neo4j-graph-examples/), sem reutilizar dados proprietários.

## 🎯 Projeto em Destaque: Automação & Análise de Dados no McDonald's (Rua do Riachuelo, SP)

Atuação técnica focada na otimização de rotinas operacionais, monitoramento de métricas em tempo real e estruturação de rotinas de análise para o restaurante McDonald's localizado na Rua do Riachuelo, São Paulo. A solução integra pipelines de dados e visualização de dashboards funcionais para suporte à tomada de decisão rápida e controle de qualidade contínuo.

## 🧠 Por que Grafos?

Em um modelo relacional, a pergunta “o que pessoas parecidas escutaram e eu ainda não escutei?” exige várias junções. Em Neo4j, os caminhos entre `Usuario`, `Musica`, `Artista` e `Genero` são os próprios dados, tornando a consulta mais natural, legível e fácil de evoluir.

## 🛡️ Governança 4.0 — Segurança e Qualidade

Este repositório adota controles automatizados de Governança 4.0 para assegurar integridade dos artefatos e do código, rastreabilidade das alterações, gestão de dependências e prevenção de exposição de credenciais, aplicados conforme o escopo técnico do projeto.

- **Quality Gate:** Validação automatizada do escopo do repositório, incluindo integridade, testes, análise estática, tipagem ou build quando aplicáveis.
- **Segurança de Segredos:** Varredura do histórico Git com Gitleaks Action v3.0.0.
- **SAST:** Análise com GitHub CodeQL para linguagens suportadas e presentes no código-fonte.
- **Dependências:** Monitoramento automatizado e revisão de vulnerabilidades conforme manifests e lockfiles existentes.
- **Menor Privilégio:** Permissões mínimas nos workflows e checkout sem persistência desnecessária de credenciais.
- **Rastreabilidade:** Commits, execuções e resultados dos controles registrados no GitHub Actions.

## 📬 CONTATOS E PERFIS

💻 **PROJECTS & PORTFOLIOS**
* **App Ecosystem / Dev Hub:**<br>https://tozato-ai-core.vercel.app
* **H-Folio Professional:**<br>https://h-folio-I0.vercel.app

🧩 **AGENSI.IO**
* **Creator:**<br>https://www.agensi.io/creators/rafael-ornelas-tozato

🐙 **CODES & REPOSITORIES**
* **GitHub:**<br>https://github.com/Rafael-TOZATO

✍️ **ARTICLES & PUBLICATIONS**
* **Medium:**<br>https://medium.com/@ornelas.tozato
* **DEV Community:**<br>https://dev.to/rafaeltozato

🪟 **MICROSOFT LEARN**
* **Perfil:**<br>https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209

💼 **LINKEDIN**
* **Perfil Profissional:**<br>https://www.linkedin.com/in/rafaeltozato81

📬 **CONTACT**
* **E-mail:**<br>ornelas.tozato@gmail.com

<div align="center">

[![Quality Gate](https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/recomendacao-musicas-neo4j/quality-gate.yml?branch=main&label=Quality%20Gate&style=for-the-badge)](https://github.com/Rafael-TOZATO/recomendacao-musicas-neo4j/actions/workflows/quality-gate.yml)
[![Gitleaks](https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/recomendacao-musicas-neo4j/gitleaks.yml?branch=main&label=Gitleaks&style=for-the-badge)](https://github.com/Rafael-TOZATO/recomendacao-musicas-neo4j/actions/workflows/gitleaks.yml)

</div>

## 📊 Modelo do Grafo

[Modelo do grafo SoundGraph](docs/modelo-grafo.svg)

### Entidades e Relacionamentos

- `(:Usuario {id, nome, pais})`
- `(:Musica {id, titulo, ano, popularidade})`
- `(:Artista {id, nome})`
- `(:Genero {nome})`
- `(:Usuario)-[:OUVIU {reproducoes, nota, ultimaVez}]->(:Musica)`
- `(:Musica)-[:CRIADA_POR]->(:Artista)`
- `(:Musica)-[:PERTENCE_A]->(:Genero)`

## 🗂️ Estrutura do Repositório

```text
data/musicas.csv                         # Dataset pequeno e reproduzível
cypher/01-schema.cypher                  # Constraints e índices
cypher/02-carga.cypher                   # Importação idempotente com LOAD CSV
cypher/03-consultas.cypher               # Perguntas de negócio e recomendação
cypher/04-evidencias.cypher              # Consultas para gerar evidências no Browser
cypher/05-limpeza.cypher                 # Limpeza controlada do dataset
docs/modelo-grafo.svg                    # Diagrama visual do modelo
docs/Dossie_Tecnico_SoundGraph_Neo4j.pdf # Dossiê técnico completo em PDF
