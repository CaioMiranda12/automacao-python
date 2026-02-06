from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from datetime import datetime
import time

def main():    
    print("=" * 50)
    print("🤖 Automação de Coleta de Dados")
    print("=" * 50)
    
    print("\n1️⃣ Abrindo o navegador Chrome...")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    print("✅ Navegador aberto!")
    
    try:
        print("\n2️⃣ Acessando o site...")
        url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
        driver.get(url)
        time.sleep(3)
        print("✅ Site carregado!")
        
        print("\n3️⃣ Coletando dados dos produtos...")
        
        produtos_elementos = driver.find_elements(By.CLASS_NAME, "product-wrapper")
        print(f"📊 Encontrados {len(produtos_elementos)} produtos")
        
        lista_produtos = []
        
        for i, produto in enumerate(produtos_elementos, 1):
            nome = produto.find_element(By.CLASS_NAME, "title").text
            
            preco = produto.find_element(By.CLASS_NAME, "price").text
            
            descricao = produto.find_element(By.CLASS_NAME, "description").text
            
            dados = {
                "ID": i,
                "Nome": nome,
                "Preço": preco,
                "Descrição": descricao
            }
            
            lista_produtos.append(dados)
            print(f"  ✓ Produto {i}: {nome}")
        
        print("\n4️⃣ Criando arquivo Excel...")
        
        tabela = pd.DataFrame(lista_produtos)
        
        agora = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome_arquivo = f"produtos_{agora}.xlsx"
        
        tabela.to_excel(nome_arquivo, index=False)
        print(f"✅ Arquivo criado: {nome_arquivo}")
        
        print("\n" + "=" * 50)
        print("✅ AUTOMAÇÃO CONCLUÍDA!")
        print("=" * 50)
        print(f"📊 Total de produtos: {len(lista_produtos)}")
        print(f"📂 Arquivo: {nome_arquivo}")
        print("=" * 50)
    
    except Exception as erro:
        print(f"\n❌ Erro: {erro}")
    
    finally:
        print("\n5️⃣ Fechando o navegador...")
        driver.quit()
        print("✅ Pronto!")


if __name__ == "__main__":
    main()
