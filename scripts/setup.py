#!/usr/bin/env python3
"""Script de setup para preparar o ambiente de desenvolvimento."""

import os
import sys
from pathlib import Path

def create_env_file():
    """Cria arquivo .env com template."""
    env_path = Path(".env")
    
    if not env_path.exists():
        env_content = """# Configurações da API
GOOGLE_API_KEY=your_google_api_key_here

# Configurações de desenvolvimento
DEBUG=True
LOG_LEVEL=INFO
"""
        with open(env_path, "w") as f:
            f.write(env_content)
        
        print("✅ Arquivo .env criado! Configure sua GOOGLE_API_KEY.")
    else:
        print("⚠️  Arquivo .env já existe.")

def create_directories():
    """Cria diretórios necessários se não existirem."""
    directories = [
        "documentos",
        "vector_store", 
        "tests",
        "src/ingestao",
        "src/app",
        "src/utils"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        
        # Criar __init__.py para pacotes Python
        if directory.startswith("src/"):
            init_file = Path(directory) / "__init__.py"
            if not init_file.exists():
                init_file.touch()
    
    print("✅ Estrutura de diretórios verificada!")

def main():
    """Função principal do setup."""
    print("🚀 Configurando ambiente do projeto...")
    
    create_directories()
    create_env_file()
    
    print("\n📋 Próximos passos:")
    print("1. Adicione sua GOOGLE_API_KEY no arquivo .env")
    print("2. Coloque o PDF 'a_republica_platao.pdf' na pasta 'documentos/'")
    print("3. Execute: python -m src.ingestao.ingest")
    print("\n✨ Setup concluído!")

if __name__ == "__main__":
    main()