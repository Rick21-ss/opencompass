from mmengine.config import read_base
from opencompass.models import OpenAIChat

# 直接在配置文件中定义模型，避免导入问题
models = [
    {
        "type": OpenAIChat,
        "abbr": "qwen3-max-preview",
        "path": "qwen3-max-preview", 
        "api_base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "api_key": "sk-b1ba35174a46487086152a4d439307fc",
        "max_seq_len": 8192,
        "batch_size": 2,
        "generation_kwargs": {"enable_search": True, "temperature": 0.0},
    },
    {
        "type": OpenAIChat,
        "abbr": "ernie-x1.1-preview", 
        "path": "ernie-x1.1-preview",
        "api_base_url": "https://qianfan.baidubce.com/v2",
        "api_key": "bce-v3/ALTAK-uARdaVcSqYLhSSlIovGNJ/7206fbda503b0f144e8d1e03626b165152e54c94",
        "max_seq_len": 4096,
        "batch_size": 2,
        "generation_kwargs": {"temperature": 0.0},
    }
]

with read_base():
    from opencompass.configs.datasets.ceval.ceval_gen import ceval_datasets
    from opencompass.configs.datasets.mmlu.mmlu_gen import mmlu_datasets

datasets = []
datasets += ceval_datasets
datasets += mmlu_datasets

work_dir = './outputs/simple_result'