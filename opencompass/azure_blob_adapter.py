from azure.storage.blob import BlobServiceClient
import os

# -------------------------- 1. 配置 Azure 存储桶信息（密钥从环境变量获取） --------------------------
AZURE_ACCOUNT_NAME = "rick21"  # 存储账户名（可保留）
AZURE_ACCOUNT_KEY = os.getenv("AZURE_STORAGE_KEY")  # 从环境变量读取密钥，不再硬编码
AZURE_CONTAINER_NAME = "opencompass"  # Blob 容器名
# ----------------------------------------------------------------------------------

# 校验密钥是否存在（避免运行时出错）
if not AZURE_ACCOUNT_KEY:
    raise ValueError("❌ 未找到 Azure 存储密钥！请先设置环境变量 AZURE_STORAGE_KEY")

# 初始化 Azure Blob 客户端
connect_str = f"DefaultEndpointsProtocol=https;AccountName={AZURE_ACCOUNT_NAME};AccountKey={AZURE_ACCOUNT_KEY};EndpointSuffix=core.windows.net"
blob_service_client = BlobServiceClient.from_connection_string(connect_str)
container_client = blob_service_client.get_container_client(AZURE_CONTAINER_NAME)


def download_from_azure(blob_path, local_save_path):
    """
    从 Azure 存储桶下载文件到本地（供 OpenCompass 读取，如数据集）
    :param blob_path: Azure 桶中的文件路径（如 "datasets/benchmark.json"）
    :param local_save_path: 本地保存路径（如 "./data/benchmark.json"）
    """
    # 创建本地目录（若不存在）
    local_dir = os.path.dirname(local_save_path)
    if not os.path.exists(local_dir):
        os.makedirs(local_dir)
    
    # 下载文件
    blob_client = container_client.get_blob_client(blob_path)
    with open(local_save_path, "wb") as f:
        f.write(blob_client.download_blob().readall())
    print(f"✅ 从 Azure 下载完成：{blob_path} → {local_save_path}")


def upload_to_azure(local_file_path, blob_save_path):
    """
    从本地上传文件到 Azure 存储桶（如 OpenCompass 的评测结果）
    :param local_file_path: 本地文件路径（如 "./output/results.json"）
    :param blob_save_path: Azure 桶中的保存路径（如 "results/results.json"）
    """
    if not os.path.exists(local_file_path):
        print(f"❌ 本地文件不存在：{local_file_path}")
        return
    
    # 上传文件
    blob_client = container_client.get_blob_client(blob_save_path)
    with open(local_file_path, "rb") as f:
        blob_client.upload_blob(f, overwrite=True)  # overwrite=True 表示覆盖同名文件
    print(f"✅ 上传到 Azure 完成：{local_file_path} → {blob_save_path}")


# -------------------------- 3. 示例：如何在 OpenCompass 中使用 --------------------------
if __name__ == "__main__":
    # 示例1：下载 Azure 桶中的测试文件（修改为实际路径）
    download_from_azure(
        blob_path="datasets/test.json",  # 对应 Azure 桶中已上传的路径
        local_save_path="./data/test.json"  # 本地保存路径（自动创建 data 文件夹）
    )

    os.makedirs("./output", exist_ok=True)
    with open("./output/test_result.json", "w") as f:
        f.write('{"accuracy": 0.95}')

    # 示例2：将 OpenCompass 的评测结果上传到 Azure 桶
    upload_to_azure(
        local_file_path="./output/test_result.json",
        blob_save_path="results/test_result.json"
    )