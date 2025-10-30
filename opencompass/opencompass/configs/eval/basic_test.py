from mmengine.config import read_base
from opencompass.models import OpenAIChat

models = [
    {
        "type": OpenAIChat,
        "abbr": "qwen-test",
        "path": "qwen3-max-preview",
        "api_base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "api_key": "sk-b1ba35174a46487086152a4d439307fc",
        "max_seq_len": 8192,
        "batch_size": 1,
        "generation_kwargs": {"enable_search": True, "temperature": 0.0},
    }
]

with read_base():
    from opencompass.configs.datasets.ceval.ceval_gen import ceval_datasets

datasets = ceval_datasets[:1]  # 只测试1个科目

work_dir = './outputs/basic_test'
