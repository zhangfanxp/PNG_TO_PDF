# PNG转PPT/PDF工具

一个基于Gradio的Web工具，支持上传多张PNG图片或ZIP压缩包，自动按文件名中的数字排序生成PPT和PDF文件。

## 功能特性

- 支持上传多张PNG图片（最多100张）
- 支持ZIP压缩文件上传（自动解压到temp文件夹）
- 根据图片文件名中的数字（如1、2、3或01、02、03等）自动排序
- 生成PPT文件，存储在`ppt`文件夹内
- 自动将PPT转换为PDF，存储在`pdf`文件夹内
- 支持PPT和PDF文件下载
- 文件命名规则：`yyyymmdd+四位流水号.pptx/pdf`

## 系统要求

- Python 3.8+
- uv（Python包管理工具）
- LibreOffice（用于PPT转PDF转换）

## 安装步骤

### 1. 安装uv（如果尚未安装）

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

或使用Homebrew（macOS）：

```bash
brew install uv
```

### 2. 安装LibreOffice

**macOS系统：**

```bash
brew install --cask libreoffice
```

**Ubuntu/Debian系统：**

```bash
sudo apt update
sudo apt install libreoffice
```

或只安装核心组件：

```bash
sudo apt update
sudo apt install libreoffice-core --no-install-recommends
```

### 3. 安装Python依赖

```bash
uv pip install -r requirements.txt
```

### 4. 验证安装

确保以下命令可以正常执行：

```bash
# 检查uv版本
uv --version

# 检查LibreOffice版本
soffice --version
```

## 使用方法

### 运行程序

```bash
uv run app.py
```

程序启动后，会在终端显示访问地址（通常是 `http://127.0.0.1:7860`）

### Web界面使用

1. 在浏览器中打开访问地址
2. 点击"上传PNG图片或ZIP文件"按钮，选择要上传的图片或ZIP压缩包
3. 点击"生成PPT和PDF"按钮
4. 等待处理完成后，可以点击下载生成的PPT和PDF文件
5. 如需清理临时文件，点击"清理临时文件"按钮

### 命令行使用（开发模式）

```bash
# 激活虚拟环境
uv venv
source .venv/bin/activate  # Linux/macOS
# 或
.venv\Scripts\activate  # Windows

# 安装依赖
uv pip install -r requirements.txt

# 运行程序
python app.py
```

## 目录结构

```
PNG_TO_PDF/
├── app.py              # 主程序文件
├── requirements.txt    # Python依赖列表
├── README.md          # 项目说明文档
├── ppt/              # PPT输出文件夹（自动创建）
├── pdf/              # PDF输出文件夹（自动创建）
└── temp/             # 临时文件夹（自动创建）
```

## 注意事项

1. 单次处理最多支持100张PNG图片
2. 图片文件名必须包含数字（如`image1.png`、`pic01.png`等）用于排序
3. 确保LibreOffice已正确安装并配置到系统PATH中
4. 临时文件会在处理完成后自动清理，也可手动点击清理按钮

## 故障排除

### LibreOffice转换失败

如果出现"PPT生成成功，但PDF转换失败"错误：

1. 检查LibreOffice是否正确安装：
   ```bash
   soffice --version
   ```

2. 如果命令不存在，需要将LibreOffice添加到PATH环境变量

### 依赖安装失败

如果`uv pip install`失败，尝试：

```bash
# 更新uv
uv self update

# 清理缓存后重装
uv pip cache clean
uv pip install -r requirements.txt
```

## 技术栈

- **Gradio**: Web界面框架
- **python-pptx**: PPT文件生成
- **Pillow**: 图片处理
- **LibreOffice**: PPT到PDF转换

## 许可证

MIT License
