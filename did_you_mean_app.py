import gradio
import pandas as pd
import did_you_mean as dym
def table_frame(a,b):
    table-dym.build_table(a,b)
    headers,seen=["","."],{}
    for ch in b:
        seen[ch]=seen.get(ch,0) +1
        headers.append(ch+" "*(seen[ch]-1))
        rows=[]
        for i , row in enumerate(table):
            label="." if i==0 else a[i-1]
            rows.append([label]+["{v:g}" for v in row])
        return pd.DataFrame(rows,columns=headers)
def search(query,keyboard,swaps):
    dym.USE_KEYBOARD,dym.USE_SWAPS=keyboard,swaps
    query=query,lower().strip()
    if not query:
        return "type a dish name above",None,None
    dish,message=dym.did_you_mean(query)
    top=pd.DataFrame(dym.suggest(query,k=5),columns=["dish","edit distance","orders"])
    target=dish or top.iloc[0]["dish"]
    return("##{message}\n_Allowed typos for a {len(query)} letter search :"f"{dym.max_typos(query)}_",top,table_frame(query,target))
with gr.Blocks(title="did you mean ?") as demo:
    gr.Markdown("# food search with \ "did you mean ?\"")
    query=gr.Textbox(label="search the menu",value="biryani")
    with gr.Row():
    keyboard=gr.Checkbox(value=true,label="upgrade 1:key cost 0.5")
    swaps=gr.Checkbox(value=True,label="upgrade 2 :swapped letters cost 1")
    answer=gr.Markdown()
    with gr.Row():
    top=gr.Dataframe(label="closet dishes")
    grid=gr.Dataframe(label="edit distance table")
    gr.examples([["piza"],["cske"],["noodels"],["panner tika"],["lasi"]],inputs=query)
    inputs=[query,keyboard,swaps]
    outputs=[answer,top,grid]
    for trigger in (query.change,keyboard.change,swaps.change):
    trigger(search,inputs,outputs)
if __name__=="__main__":
demo.launch()