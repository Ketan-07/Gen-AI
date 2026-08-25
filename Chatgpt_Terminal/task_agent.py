from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
    )

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
                                                             # MessagesPlaceholder is used to insert some messages inside the prompt.
    ("human", "{history}")                              # The variable_name is used to specify which messages to insert.
])

chain = prompt | llm | StrOutputParser()

store = {}

def get_session_history(session_id):
    if session_id not in store:
        store[session_id] = []     # Python Memory
    return store[session_id]


'''
start 

session_id = session_1

user input - 

Don you want to continue the session 
yes
no

create new session or exit

'''

session_id = 1

print("------------START-----------")

while True:
    user_input = input('''
                        Enter your query....
                        or
                        for exit type => exit \n''').lower()
    if user_input == "exit":
        print("Exiting the session...THANK YOU🙌")  
        break

    try:
        history = get_session_history(session_id)   # List
        history.append({'user_query':user_input})
        res = chain.invoke({'history':history})
        history.append({'response' : res})
        store[session_id] = history
        print(f'''
        User : {user_input},
        Bot : {res}
        ''')

    except Exception as e:
        print(f"Error => {e}")
        break

    new_session = input('''
    If you want to continue with same session type ->  yes
    For new session type => No
    ''').lower()

    if new_session == 'no':
        session_id += 1


'''  Instead of chain use agents '''