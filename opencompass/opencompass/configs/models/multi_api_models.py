from opencompass.models import OpenAIChat
import os

# 阿里云Qwen3配置
qwen3_config = {
    "type": OpenAIChat,
    "abbr": "qwen3-max-preview",
    "path": "qwen3-max-preview",
    "api_base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "api_key": os.getenv("DASHSCOPE_API_KEY", "sk-b1ba35174a46487086152a4d439307fc"),
    "max_seq_len": 8192,
    "batch_size": 2,
    "generation_kwargs": {"enable_search": True, "temperature": 0.7},
    "meta": {"model_type": "qwen3", "human_readable_name": "Qwen3 Max (API)"}
}

# 百度ERNIE配置
ernie_config = {
    "type": OpenAIChat,
    "abbr": "ernie-x1.1-preview",
    "path": "ernie-x1.1-preview",
    "api_base_url": "https://qianfan.baidubce.com/v2",
    "api_key": os.getenv("QIANFAN_API_KEY", "bce-v3/ALTAK-uARdaVcSqYLhSSlIovGNJ/7206fbda503b0f144e8d1e03626b165152e54c94"),
    "max_seq_len": 4096,
    "batch_size": 2,
    "generation_kwargs": {"temperature": 0.7},  # 移除ERNIE不支持的enable_search
    "meta": {"model_type": "ernie", "human_readable_name": "ERNIE X1.1 (API)"}
}

# 暴露models列表（供评估配置导入）
models = [qwen3_config, ernie_config]
__all__ = ["models"]