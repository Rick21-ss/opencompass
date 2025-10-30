from opencompass.cli.main import main
import os
import time
# 适配实际路径：从 opencompass/utils 目录导入 azure_blob_adapter（注意路径层级）
try:
    from opencompass.utils.azure_blob_adapter import upload_to_azure
except ImportError:
    # 若导入失败，提示具体路径问题
    raise ImportError(
        "❌ 未找到 azure_blob_adapter.py！\n"
        "请确认文件路径是否为：/Users/shuishui/Desktop/opencompass/opencompass/opencompass/utils/azure_blob_adapter.py\n"
        "或检查 opencompass 目录是否已添加到Python路径"
    )


def batch_upload_opencompass_results(local_result_root, azure_container_prefix="opencompass_results"):
    """
    批量上传OpenCompass评测结果到Azure
    :param local_result_root: 本地评测结果根目录（如 outputs/simple_qa_results）
    :param azure_container_prefix: Azure桶中结果的根文件夹前缀
    """
    if not os.path.exists(local_result_root):
        print(f"⚠️ 本地评测结果目录不存在：{local_result_root}，跳过上传")
        return

    # 生成Azure中的唯一结果目录（时间+本地目录名，避免文件覆盖）
    current_time = time.strftime("%Y%m%d_%H%M%S", time.localtime())
    azure_result_root = f"{azure_container_prefix}/{current_time}_{os.path.basename(local_result_root)}"
    print(f"\n📤 开始上传评测结果到Azure，目标路径：{azure_result_root}")

    # 递归上传所有结果文件（保留本地目录结构）
    for root, dirs, files in os.walk(local_result_root):
        for file in files:
            local_file_path = os.path.join(root, file)
            # 计算Azure中的相对路径（和本地结果目录结构一致）
            relative_path = os.path.relpath(local_file_path, local_result_root)
            azure_blob_path = os.path.join(azure_result_root, relative_path)
            
            # 调用 azure_blob_adapter.py 中的 upload_to_azure 函数
            upload_to_azure(local_file_path=local_file_path, blob_save_path=azure_blob_path)

    print(f"\n🎉 所有评测结果上传完成！Azure完整路径：{azure_result_root}")


if __name__ == '__main__':
    # 1. 执行OpenCompass核心评测（原有逻辑不变）
    main()

    # 2. 评测完成后自动上传结果（关键：替换为你的实际本地结果目录）
    # 若后续修改 -w 指定的目录，需同步更新这里的路径
    LOCAL_RESULT_DIR = "outputs/simple_qa_results"
    
    # 触发批量上传
    batch_upload_opencompass_results(local_result_root=LOCAL_RESULT_DIR)