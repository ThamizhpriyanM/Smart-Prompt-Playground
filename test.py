from openai import OpenAI
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate 
import os, json
   
load_dotenv()
client = OpenAI(
    api_key = os.getenv("OPENAI_API_KEY"),
    base_url = "https://api.groq.com/openai/v1"
)

saved_prompts = []

def run_prompt(system, user, temp = 0.7):
    r = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages=[
            {"role" : "system", "content" : system},
            {"role" : "user", "content" : user}
        ],
        temperature = temp
    )
    return r.choices[0].message.content, r.usage.total_tokens

def save_results(system, user, result, token):
    saved_prompts.append({
        "system" : system,"user" : user,
        "result" : result, "token" : token
    })
    print("[saved.]")

def export_results():
    with open("prompt_result.json","w") as f:
        json.dump(saved_prompts, f, indent=2)
        print(f"Exported {len(saved_prompts)} prompts to prompt_result.json")

def main():
    print("\n=== Prompt play ground ===")
    print("\nEnter'quit' to end the conversation'\n")
    while True:
        system = input("System prompt: ")
        if system == "quit" : export_results();break
        user = input("User message: ")
        temp = input("Temperature(0 - 1, default 0.7): ") or "0.7"
        result, token = run_prompt(system, user, float(temp))
        
        print(f"\n Result ({token} tokens) : \n {result} \n")
        if input("save this? (Y/N): ") == "Y":
            save_results(system,user, result, token)



if __name__ == "__main__":
    main()









