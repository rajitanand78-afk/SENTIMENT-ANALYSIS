from textblob import TextBlob
from colorama import init,Fore,Style
init()
print(f"{Fore.CYAN}WELCOME TO SENTIMENT SPY{Style.RESET_ALL}")
history=[]
while True:
    a=str(input('<< TYPE A MESSAGE')).strip()
    if a.lower()=="exit":
        print("GOODBYE")
        break
    elif a.lower()=="reset":
        history.clear()
        print("YOUR HISTORY HAS BEEN CLEARED")
        continue
    elif a.lower()=="history":
        if not history:
            print("THERE IS NO HISTORY")
        else:
            for i,(s,p,e) in enumerate(history,1):
                print(i,s,p,e)
    else:
        ob=TextBlob(a)
        p=ob.sentiment.polarity
        if p>0.25:
            sentiment,color,emoji="positive",Fore.GREEN,"😀"
        elif p<-0.25:
            sentiment,color,emoji="negative",Fore.RED,"😢"
        else:
            sentiment,color,emoji="netral",Fore.ORANGE,"😐" 
        print(f"{color}{a},{p},{sentiment},{emoji}")
        history.append((a,p,emoji,sentiment))




