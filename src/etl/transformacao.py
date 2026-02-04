import pandas as pd
import os

def processar_arquivo(caminho_entrada):
    """
    Lê o arquivo bruto, filtra despesas e padroniza as colunas.
    """
    print(f"Processando: {caminho_entrada}")
    
    try:
        df = pd.read_csv(caminho_entrada, sep=';', encoding='utf-8', decimal=',')
        
        termo_busca = 'EVENTOS|SINISTROS' 
        df_filtrado = df[df['DESCRICAO'].str.contains(termo_busca, case=False, na=False)].copy()
        
        print(f"Linhas originais: {len(df)} -> Linhas de Despesa: {len(df_filtrado)}")
        
        df_filtrado['DATA'] = pd.to_datetime(df_filtrado['DATA'])
        
        df_filtrado['Ano'] = df_filtrado['DATA'].dt.year
        df_filtrado['Trimestre'] = (df_filtrado['DATA'].dt.month - 1) // 3 + 1
        df_filtrado['Trimestre'] = df_filtrado['Trimestre'].astype(str) + 'T' 
        
        df_final = df_filtrado.rename(columns={
            'REG_ANS': 'RegistroANS',
            'VL_SALDO_FINAL': 'Valor'
        })
        
        df_final['CNPJ'] = 'A_DEFINIR' 
        df_final['RazaoSocial'] = 'A_DEFINIR'
        
        colunas_desejadas = ['RegistroANS', 'CNPJ', 'RazaoSocial', 'Trimestre', 'Ano', 'Valor', 'DESCRICAO']
        return df_final[colunas_desejadas]
        
    except Exception as e:
        print(f"Erro ao processar arquivo: {e}")
        return None

if __name__ == "__main__":
    caminho = "./downloads_ans/3T2023.csv"
    if os.path.exists(caminho):
        df_resultado = processar_arquivo(caminho)
        
        if df_resultado is not None:
            print("\n--- Amostra do Resultado Final ---")
            print(df_resultado.head())
            
            df_resultado.to_csv("teste_consolidado.csv", index=False, sep=';', encoding='utf-8')
            print("\nArquivo 'teste_consolidado.csv' gerado na raiz para conferência.")
    else:
        print("Arquivo de entrada não encontrado. Rode o main.py primeiro.")