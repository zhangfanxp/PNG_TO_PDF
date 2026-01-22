import gradio as gr
from pptx import Presentation
from pptx.util import Inches, Pt
from PIL import Image
import os
import re
import zipfile
import py7zr
import shutil
from datetime import datetime
import subprocess


def extract_number(filename):
    match = re.search(r"(\d+)", filename)
    if match:
        return int(match.group(1))
    return 0


def process_files(uploaded_files):
    temp_dir = "temp"
    ppt_dir = "ppt"
    pdf_dir = "pdf"

    for directory in [temp_dir, ppt_dir, pdf_dir]:
        os.makedirs(directory, exist_ok=True)

    png_files = []

    for file_info in uploaded_files:
        file_path = file_info.name
        file_name = os.path.basename(file_path)

        if file_name.lower().endswith(".zip"):
            extract_dir = os.path.join(
                temp_dir, f"extracted_{os.path.splitext(file_name)[0]}"
            )
            os.makedirs(extract_dir, exist_ok=True)

            with zipfile.ZipFile(file_path, "r") as zip_ref:
                zip_ref.extractall(extract_dir)

            for root, dirs, files in os.walk(extract_dir):
                for f in files:
                    if f.lower().endswith(".png"):
                        png_files.append(os.path.join(root, f))
        elif file_name.lower().endswith(".7z"):
            extract_dir = os.path.join(
                temp_dir, f"extracted_{os.path.splitext(file_name)[0]}"
            )
            os.makedirs(extract_dir, exist_ok=True)

            with py7zr.SevenZipFile(file_path, mode="r") as z:
                z.extractall(extract_dir)

            for root, dirs, files in os.walk(extract_dir):
                for f in files:
                    if f.lower().endswith(".png"):
                        png_files.append(os.path.join(root, f))
        elif file_name.lower().endswith(".png"):
            png_files.append(file_path)

    if len(png_files) == 0:
        return None, None, "未找到PNG图片文件"

    if len(png_files) > 100:
        return None, None, "图片数量超过100张限制"

    png_files.sort(key=lambda x: extract_number(os.path.basename(x)))

    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    for png_path in png_files:
        slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(slide_layout)

        try:
            img = Image.open(png_path)
            img_width, img_height = img.size

            slide_width = prs.slide_width
            slide_height = prs.slide_height

            width_ratio = slide_width / Inches(img_width / 96)
            height_ratio = slide_height / Inches(img_height / 96)
            ratio = min(width_ratio, height_ratio)

            pic_width = Inches(img_width / 96 * ratio)
            pic_height = Inches(img_height / 96 * ratio)

            left = (slide_width - pic_width) / 2
            top = (slide_height - pic_height) / 2

            slide.shapes.add_picture(
                png_path, left, top, width=pic_width, height=pic_height
            )
        except Exception as e:
            print(f"Error adding image {png_path}: {e}")
            continue

    today = datetime.now().strftime("%Y%m%d")
    existing_ppts = [
        f for f in os.listdir(ppt_dir) if f.startswith(today) and f.endswith(".pptx")
    ]
    serial_num = len(existing_ppts) + 1
    serial_str = f"{serial_num:04d}"

    ppt_filename = f"{today}{serial_str}.pptx"
    ppt_path = os.path.join(ppt_dir, ppt_filename)
    prs.save(ppt_path)

    pdf_filename = f"{today}{serial_str}.pdf"
    pdf_path = os.path.join(pdf_dir, pdf_filename)

    try:
        subprocess.run(
            [
                "soffice",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                pdf_dir,
                ppt_path,
            ],
            check=True,
            capture_output=True,
        )
    except subprocess.CalledProcessError as e:
        print(f"LibreOffice conversion failed: {e}")
        return ppt_path, None, "PPT生成成功，但PDF转换失败（请确保已安装LibreOffice）"

    shutil.rmtree(temp_dir, ignore_errors=True)

    return ppt_path, pdf_path, "处理成功！"


def clear_temp():
    temp_dir = "temp"
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, ignore_errors=True)
    return "临时文件已清理"


with gr.Blocks(title="PNG转PPT/PDF工具") as demo:
    gr.Markdown("# PNG转PPT/PDF工具")
    gr.Markdown(
        "上传PNG图片或ZIP/7Z压缩包（最多100张图片），自动按文件名中的数字排序生成PPT和PDF文件"
    )

    with gr.Row():
        file_input = gr.File(
            file_count="multiple",
            file_types=[".png", ".zip", ".7z"],
            label="上传PNG图片或ZIP/7Z文件",
        )

    with gr.Row():
        submit_btn = gr.Button("生成PPT和PDF", variant="primary")
        clear_btn = gr.Button("清理临时文件")

    with gr.Row():
        ppt_output = gr.File(label="下载PPT文件")
        pdf_output = gr.File(label="下载PDF文件")

    status_output = gr.Textbox(label="状态信息", interactive=False)

    submit_btn.click(
        fn=process_files,
        inputs=[file_input],
        outputs=[ppt_output, pdf_output, status_output],
    )

    clear_btn.click(fn=clear_temp, outputs=[status_output])


if __name__ == "__main__":
    demo.launch(share=False)
