import gradio as gr
import detective_starter as d
def investigate(text):
    if not text.strip():
        if not text.strip():
            return {}, "type or paste a message above"
        ranking=d.rank_languages(text)
        verdict=d.detect(text)
        if verdict == "Unknown":
            report="### verdict: unknown\nNot enough evidence. try a longer message"
        else:
            evidence=d.clues(text,verdict,n=8)
            report=f"### verdict: {verdict}\n **Evidence** (shared 3-letter chunks):"+"  ".join(f"`{g.replace(' ','_')}`" for g in evidence)
        return dict(ranking),report
def languages_known():
    lines=[f"-**{name}**:{len(profile)} different 3-letter chunks" for name,profile in d.PROFILES.items()]
    return f"the detective knows**{len(d.PROFILES)}** languages:\n\n"+"\n".join(lines)
with gr.Blocks(title="language detective") as demo:
    gr.Markdown("# language detective")
    with gr.Tab("Investigate"):
        text=gr.Textbox(lines=3,label="Mystery message")
        report=gr.Markdown()
        scores=gr.Label(num_top_classes=10,label="fingerprint match for every language")
        gr.Examples([["je voudrais un  croissant et un chocolat chaud,s'il vous plait."],
                     ["yaar aaj bahut garmi hai, chalo icecream khaane chalte hain."],
                     ["la pasta e buona"],["pizza"]],inputs=text)
    with gr.Tab("languages i know"):
        known=gr.Markdown()
    text.change(investigate,text,[scores,report])
    demo.load(language_known,None,known)
if __name__=="__main__":
    demo.launch()