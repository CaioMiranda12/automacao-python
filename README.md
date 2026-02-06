# 🤖 Automação - Python + Selenium

## 📖 O que este projeto faz?

Este programa:
1. Abre o navegador Chrome automaticamente
2. Acessa um site de produtos
3. Coleta informações (nome, preço, descrição)
4. Salva tudo em um arquivo Excel
5. Fecha o navegador

---

## 🛠️ O que você precisa instalar

### 1. Python
- Baixe em: https://www.python.org/downloads/
- Versão: 3.10 ou mais recente
- ⚠️ **Importante:** Marque a opção "Add Python to PATH"

### 2. Google Chrome
- Já deve estar instalado no seu computador
- Se não tiver: https://www.google.com/chrome/

---

## 🚀 Como executar (Passo a Passo)

### Windows

**1. Abra o CMD ou PowerShell na pasta do projeto**

**2. Instale as bibliotecas:**
```cmd
pip install selenium pandas openpyxl webdriver-manager
```

**3. Execute o programa:**
```cmd
python automacao.py
```

### Linux / Mac

**1. Abra o Terminal na pasta do projeto**

**2. Instale as bibliotecas:**
```bash
pip3 install selenium pandas openpyxl webdriver-manager
```

**3. Execute o programa:**
```bash
python3 automacao.py
```

---

## 📺 O que vai acontecer?

Você vai ver no seu terminal:

```
==================================================
🤖 Automação de Coleta de Dados
==================================================

1️⃣ Abrindo o navegador Chrome...
✅ Navegador aberto!

2️⃣ Acessando o site...
✅ Site carregado!

3️⃣ Coletando dados dos produtos...
📊 Encontrados 21 produtos
  ✓ Produto 1: Asus VivoBook X441NA-GA190
  ✓ Produto 2: Asus VivoBook 15 X540NA-GQ008T
  ...

4️⃣ Criando arquivo Excel...
✅ Arquivo criado: produtos_20240215_143022.xlsx

==================================================
✅ AUTOMAÇÃO CONCLUÍDA!
==================================================
📊 Total de produtos: 21
📂 Arquivo: produtos_20240215_143022.xlsx
==================================================

5️⃣ Fechando o navegador...
✅ Pronto!
```

E um arquivo Excel será criado na mesma pasta! 📊

---

## 📂 Estrutura do Projeto

```
automacao-python/
├── automacao.py          ← O programa
├── requirements.txt      ← Lista de bibliotecas
└── README.md            ← Este arquivo
```

---

## 🧐 Como funciona o código?

### Bibliotecas usadas:

```python
selenium          # Controla o navegador
pandas            # Organiza os dados em tabela
openpyxl          # Cria o arquivo Excel
webdriver-manager # Baixa o ChromeDriver automaticamente
```

### Estrutura do código:

1. **Importações** - Carrega as bibliotecas
2. **Função main()** - Onde tudo acontece
3. **Passo 1:** Abre o Chrome
4. **Passo 2:** Acessa o site
5. **Passo 3:** Coleta os dados
6. **Passo 4:** Cria o Excel
7. **Passo 5:** Fecha o navegador

---

## 🆘 Problemas Comuns

### "python não é reconhecido"
**Solução:** Você não instalou o Python ou esqueceu de marcar "Add to PATH"
- Reinstale o Python marcando essa opção

### "pip não é reconhecido"
**Solução:** Use:
```bash
python -m pip install selenium pandas openpyxl webdriver-manager
```

### "ChromeDriver não funciona"
**Solução:** Atualize o Google Chrome para a versão mais recente

### "Módulo não encontrado"
**Solução:** Instale as bibliotecas:
```bash
pip install selenium pandas openpyxl webdriver-manager
```
---