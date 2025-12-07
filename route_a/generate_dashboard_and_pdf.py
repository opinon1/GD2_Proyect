
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import markdown
import os
import re
import base64
import json
import urllib.request

# --- Constants ---
CLUSTER_A_TIME = 219.75
CLUSTER_B_TIME = 172.29
SPEEDUP = CLUSTER_A_TIME / CLUSTER_B_TIME

OUTPUT_DIR = "route_a"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- 1. Mermaid to Image (via Mermaid.ink) ---
def generate_mermaid_image(md_text):
    # Find mermaid block
    match = re.search(r'```mermaid([\s\S]*?)```', md_text)
    if not match:
        print("No mermaid block found.")
        return md_text
    
    mermaid_code = match.group(1).strip()
    
    # Encode for Mermaid.ink
    graph_bytes = mermaid_code.encode("utf8")
    base64_bytes = base64.b64encode(graph_bytes)
    base64_string = base64_bytes.decode("ascii")
    
    image_url = f"https://mermaid.ink/img/{base64_string}?bgColor=white"
    output_path = f"{OUTPUT_DIR}/mermaid_diagram.png"
    
    print(f"Downloading Mermaid diagram from: {image_url}")
    try:
        # User-Agent is often required for APIs
        req = urllib.request.Request(
            image_url, 
            data=None, 
            headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36'}
        )
        with urllib.request.urlopen(req) as response, open(output_path, 'wb') as out_file:
            data = response.read()
            out_file.write(data)
        print(f"Saved mermaid diagram to {output_path}")
        
        # Replace the code block with the image link
        new_md = re.sub(r'```mermaid[\s\S]*?```', '![Architecture Diagram](route_a/mermaid_diagram.png)', md_text)
        return new_md
        
    except Exception as e:
        print(f"Failed to download mermaid image: {e}")
        print("Falling back to text block or previous diagram.")
        return md_text

# --- 2. Generate Performance Charts ---
def generate_charts():
    # 2.1 Execution Time
    fig, ax = plt.subplots(figsize=(6, 4))
    configs = ['Cluster A (2 vs)', 'Cluster B (3 vs)']
    times = [CLUSTER_A_TIME, CLUSTER_B_TIME]
    colors = ['#FFCDD2', '#C8E6C9']
    
    bars = ax.bar(configs, times, color=colors)
    ax.set_ylabel('Execution Time (seconds)')
    ax.set_title('Impact of Adding Workers')
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}s', ha='center', va='bottom')
    
    plt.savefig(f"{OUTPUT_DIR}/execution_time_chart.png", dpi=100)
    plt.close()

    # 2.2 Speedup
    fig, ax = plt.subplots(figsize=(6, 4))
    speedups = [1.0, SPEEDUP]
    
    bars = ax.bar(configs, speedups, color=['gray', 'gold'])
    ax.set_ylabel('Speedup Factor (vs Baseline)')
    ax.set_title(f'Scalability: {SPEEDUP:.2f}x Speedup')
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}x', ha='center', va='bottom')
    
    plt.savefig(f"{OUTPUT_DIR}/speedup_chart.png", dpi=100)
    plt.close()
    print("Generated charts.")

# --- 3. Compile HTML ---
def generate_html():
    input_filename = f"{OUTPUT_DIR}/REPORT_TEMPLATE.md"
    output_filename = f"Proyecto_Final_RouteA.html"
    
    with open(input_filename, "r", encoding="utf-8") as f:
        md_text = f.read()
    
    # 1. Process Mermaid: Compile to Image and replace in MD
    md_text = generate_mermaid_image(md_text)
         
    # 2. Fix paths for HTML rendering
    # Ensure all route_a/ prefixes are correct
    md_text = md_text.replace("(GSS_scrennshot.png)", "(route_a/GSS_scrennshot.png)")
    md_text = md_text.replace("(dataproc_screenshot.png)", "(route_a/dataproc_screenshot.png)")
    
    # 3. Inject Performance Charts
    analysis_header = "### 5. Análisis Crítico"
    charts_html = '\n\n<div style="display:flex; gap:10px;"><img src="route_a/execution_time_chart.png" width="45%"><img src="route_a/speedup_chart.png" width="45%"></div>\n'
    md_text = md_text.replace(analysis_header, analysis_header + charts_html)

    # 4. Convert to HTML
    html_text = markdown.markdown(md_text, extensions=['tables'])
    
    # 5. Styling
    css = """
    <style>
        body { font-family: 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 11pt; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 40px; color: #333; }
        h1 { color: #1a237e; border-bottom: 2px solid #1a237e; padding-bottom: 10px; margin-bottom: 30px; }
        h2 { color: #0d47a1; margin-top: 40px; border-bottom: 1px solid #eee; padding-bottom: 5px; }
        h3 { color: #1565c0; margin-top: 30px; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; font-size: 0.9em; box-shadow: 0 0 20px rgba(0, 0, 0, 0.1); }
        th, td { border: 1px solid #ddd; padding: 12px 15px; text-align: left; }
        th { background-color: #009879; color: #ffffff; text-transform: uppercase; letter-spacing: 0.03em; }
        tr:nth-of-type(even) { background-color: #f3f3f3; }
        img { max-width: 100%; height: auto; margin: 20px 0; border: 1px solid #ddd; border-radius: 4px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        code { background-color: #f5f5f5; padding: 2px 5px; border-radius: 3px; font-family: monospace; color: #d63384; }
        blockquote { border-left: 4px solid #1565c0; margin: 0; padding-left: 20px; color: #555; font-style: italic; background: #f9f9f9; padding: 10px 20px; }
        @media print {
            body { max-width: none; padding: 0; margin: 1cm; }
            a { text-decoration: none; color: black; }
            .no-print { display: none; }
        }
    </style>
    """
    
    full_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Proyecto Final</title>{css}</head><body>{html_text}</body></html>"
    
    with open(output_filename, "w", encoding="utf-8") as result_file:
        result_file.write(full_html)
    
    print(f"HTML successfully generated: {output_filename}")

if __name__ == "__main__":
    generate_charts()
    generate_html()
