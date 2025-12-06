import requests
from config import HF_KEY
from colorama import Fore,Style,init
init(autoreset=True)
Default_model="google/pegasus-xsum"
def build_api_url(model_name):
    return f"https://router.huggingface.co/hf-inference/models/{model_name}"
def query(payload,model_name=Default_model):
    url=build_api_url(model_name)
    headers={
        "Authorization":f"Bearer {HF_KEY}",
        "Content-Type":"application/json"
    }
    response=requests.post(url,headers=headers,json=payload)
    try:
        return response.json()
    except:
        return{"error":"Invalid Json response"}
def summarize_text(text,min_length,max_length,model_name=Default_model):
    payload={
        "inputs":text,
        "parameters":{
            "min_length":min_length,
            "max_length":max_length
        }
    }
    print(Fore.BLUE
          
           + Style.BRIGHT+
          f"\n Performing summarization via model: {model_name}\n")
    result=query(payload,model_name)
    if(
        isinstance(result,list)
        and len(result)>0
        and isinstance(result[0],dict)
        and "summary_text"in result[0]
    ):
        return result[0]["summary_text"]
    print(Fore.RED+"Error from API",result)
    return None

if __name__=='__main__':
    print(Fore.YELLOW + Style.BRIGHT+"Hi there what is your name?")
    user_name=input("yourname:").strip()or "user"

    print(Fore.GREEN +f"WELCOME,{user_name}! LETS SUMMARIZE SOMETHING")

    print(Fore.YELLOW+'\nPlease enter the text you wan tto summarize:')
    user_text=input("> ").strip()

    if not user_text:
        print(Fore.RED+"No text entered . exiting")
        exit()
    
    print("Enter a hugging face model name (or leave blank for default):")
    model_choice=input("model:").strip()or Default_model

    print("choose summarization type")
    print("1.short")
    print("2.long")
    style_c=input("enter 1/2").strip()

    if style_c=="2":
        min_length,max_length=80,200
    else:
        min_length,max_length=50,150
    
    summary=summarize_text(user_text,min_length,max_length,model_choice)
    if summary:
        print(summary)
    else:
        print("error")





