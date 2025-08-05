from PyPDF2 import PdfMerger
import os
import logging

# 设置日志记录
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_pdf_files_by_mtime(pdf_dir):
    """
    获取指定目录下的所有PDF文件路径，并按修改时间排序。
    
    :param pdf_dir: 包含PDF文件的目录路径
    :return: 按修改时间排序的PDF文件路径列表
    """
    pdf_files = []
    for filename in os.listdir(pdf_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pdf_dir, filename)
            if os.path.isfile(pdf_path):
                pdf_files.append((os.path.getmtime(pdf_path), pdf_path))
    
    # 按修改时间排序
    pdf_files.sort(key=lambda x: x[0])
    return [pdf_path for _, pdf_path in pdf_files]

def merge_pdfs(pdf_dir, output_file):
    """
    合并指定目录下的所有PDF文件到一个输出文件中。
    
    :param pdf_dir: 包含PDF文件的目录路径
    :param output_file: 输出合并后的PDF文件路径
    """
    # 检查PDF目录是否存在
    if not os.path.exists(pdf_dir):
        logger.error(f"目录 {pdf_dir} 不存在。")
        raise FileNotFoundError(f"目录 {pdf_dir} 不存在。")
    
    # 检查输出路径是否为有效的PDF文件路径
    if not output_file.endswith(".pdf"):
        logger.error(f"输出文件路径 {output_file} 不是有效的PDF文件路径。")
        raise ValueError(f"输出文件路径 {output_file} 不是有效的PDF文件路径。")
    
    # 获取所有PDF文件路径
    pdf_files = get_pdf_files_by_mtime(pdf_dir)
    if not pdf_files:
        logger.warning(f"目录 {pdf_dir} 中没有找到任何PDF文件。")
        return
    
    # 创建PdfMerger对象
    merger = PdfMerger()
    
    # 合并PDF文件
    for pdf_path in pdf_files:
        try:
            merger.append(pdf_path)
            logger.info(f"已合并文件: {pdf_path}")
        except Exception as e:
            logger.error(f"合并文件 {pdf_path} 时出错: {e}")
    
    # 写入合并后的PDF文件到指定的输出路径，并关闭PdfMerger对象
    try:
        merger.write(output_file)
        merger.close()
        logger.info(f"合并后的PDF文件已保存至: {os.path.abspath(output_file)}")
    except Exception as e:
        logger.error(f"写入合并后的PDF文件时出错: {e}")

# 设置包含PDF的文件夹路径为当前文件夹路径
pdf_dir = os.getcwd()

# 设置输出文件路径为当前文件夹路径
output_file = os.path.join(pdf_dir, "merged.pdf")

# 合并PDF文件
merge_pdfs(pdf_dir, output_file)
