from langchain_openai import ChatOpenAI  # Importa a classe para usar o modelo de chat da OpenAI via LangChain

from langchain.prompts import PromptTemplate  # Importa a classe para criar templates de prompts com variáveis
from dotenv import load_dotenv  # Importa a função para carregar variáveis de ambiente do arquivo .env
import os  # Importa o módulo para acessar variáveis de ambiente e interagir com o sistema operacional

load_dotenv()  # Carrega as variáveis definidas no arquivo .env para o ambiente de execução
api_key = os.getenv("OPENAI_API_KEY")  # Busca a chave da API da OpenAI que está no arquivo .env e armazena na variável

# Definição das variáveis para personalizar o plano de estudos
numero_semanas = 4  # Quantidade de semanas para o plano
assunto = "programação em Python"  # Tema principal do estudo
nivel = "iniciante"  # Nível do aluno: iniciante, intermediário ou avançado

# Criação do template de prompt com variáveis que serão substituídas dinamicamente
modelo_de_prompt = PromptTemplate(
    input_variables=["numero_semanas", "assunto", "nivel"],  # Variáveis que vão no prompt
    template="""
    Crie um plano de estudos de {numero_semanas} semanas para um aluno 
    {nivel} que quer aprender {assunto}. Divida os tópicos semana a semana.
    """
)

# Substitui os placeholders do template pelos valores definidos nas variáveis acima
prompt = modelo_de_prompt.format(
    numero_semanas=numero_semanas,
    assunto=assunto,
    nivel=nivel
)

# Exibe o prompt final formatado
print(prompt)


# Cria a instância do modelo ChatOpenAI, configurando a API key, o modelo e temperatura (criatividade)
modelo = ChatOpenAI(api_key=api_key, model_name="gpt-3.5-turbo", temperature=0.7)

# Envia o prompt para o modelo gerar uma resposta (invoca o modelo com o texto do prompt)
response = modelo.invoke(prompt)

print(response.content)  # Imprime o conteúdo da resposta gerada pelo modelo (o plano de estudos)
