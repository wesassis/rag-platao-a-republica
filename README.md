# 🏛️ RAG - A República de Platão

Um sistema RAG (Retrieval-Augmented Generation) que permite conversar diretamente com a obra clássica "A República" de Platão, utilizando técnicas modernas de IA e seguindo as melhores práticas de MLOps.

## 🚀 Visão Geral

Este projeto demonstra a implementação completa de um sistema RAG profissional, desde a ingestão de dados até o deploy automatizado, seguindo metodologias rigorosas de engenharia de software.

### 🛠️ Stack Tecnológica
- **LLM**: Google GenAI (Gemini) via API
- **Framework de Orquestração**: LangChain
- **Banco de Dados Vetorial**: FAISS (local)
- **Frontend**: Streamlit
- **Deploy**: Hugging Face Spaces
- **CI/CD**: GitHub Actions
- **Versionamento**: Git com Git Flow

### 📐 Metodologia
- **Git Flow**: `main` (produção) → `develop` (desenvolvimento) → `feature/*` → `release/*`
- **Commits Convencionais**: `feat()`, `fix()`, `docs()`, `tarefa()`, `refatora()`
- **Versionamento Semântico**: v1.0.0, v1.1.0, etc.

## 🏗️ Arquitetura

```
rag-platao-a-republica/
├── .github/workflows/      # CI/CD automatizado
├── src/
│   ├── ingestao/          # Pipeline ETL do PDF
│   ├── app/               # Interface Streamlit
│   └── utils/             # Configurações centralizadas
├── tests/                 # Testes automatizados  
├── vector_store/          # Índices FAISS (Git LFS)
├── documentos/            # PDF da obra
├── app.py                 # Entry point HF Spaces
└── requirements.txt       # Dependências
```

## 🚦 Status do Projeto

🚧 **Em Desenvolvimento** - Fase de estruturação inicial

- ✅ Estrutura base criada
- ⏳ Pipeline de ingestão em desenvolvimento
- ⏳ Interface Streamlit em desenvolvimento  
- ⏳ CI/CD em configuração

## 🔧 Setup Local

### Pré-requisitos
- Python 3.8+
- Git
- Conta Google Cloud (para API Key)
- Conta Hugging Face (para deploy)

### Instalação
```bash
# Clonar repositório
git clone https://github.com/wesassis/rag-platao-a-republica.git
cd rag-platao-a-republica

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.example .env
# Adicionar sua GOOGLE_API_KEY no arquivo .env
```

## 📚 Sobre A República

"A República" (Politeia) é um diálogo socrático escrito por Platão por volta de 380 a.C., explorando temas fundamentais como:

- ⚖️ **Justiça** - individual e social
- 🏛️ **Estado Ideal** - estrutura política perfeita
- 🧠 **Alma** - razão, coragem, temperança  
- 💡 **Mundo das Ideias** - teoria do conhecimento
- 🎭 **Educação** - formação do cidadão ideal

## 🤝 Contribuição

Este projeto segue o Git Flow. Para contribuir:

1. Fork o projeto
2. Crie uma feature branch: `git checkout -b feature/nova-funcionalidade`
3. Commit suas mudanças: `git commit -m 'feat(componente): nova funcionalidade'`
4. Push para a branch: `git push origin feature/nova-funcionalidade`
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🙏 Agradecimentos

- Platão, pela obra atemporal
- Comunidade open-source pelas ferramentas incríveis
- Hugging Face pela plataforma de deploy

---

*Desenvolvido com ❤️ como projeto de portfólio em MLOps e RAG*