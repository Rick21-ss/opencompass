from mmengine.config import read_base
from opencompass.models import OpenAIChat
import os

# 直接在配置文件中定义模型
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
        "retry": 3,  # 增加重试次数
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
        "retry": 3,  # 增加重试次数
    }
]

with read_base():
    from opencompass.configs.datasets.ceval.ceval_gen import ceval_datasets
    from opencompass.configs.datasets.mmlu.mmlu_gen import mmlu_datasets

# 使用完整的数据集
datasets = []
datasets += ceval_datasets  # 57个CEval科目
datasets += mmlu_datasets   # 67个MMLU科目

work_dir = './outputs/full_evaluation'

# 评测配置优化
max_out_len = 2048  # 最大输出长度

eval_config = {
    'evaluator': {
        'type': 'GenEvaluator',
        'pred_postprocessor': {
            'type': 'first_option_postprocess',
            'options': ['A', 'B', 'C', 'D']
        }
    },
    'partitioner': {
        'type': 'SizePartitioner',
        'max_task_size': 1000,  # 任务大小
        'gen_task_coef': 10,    # 生成任务系数
    },
    'runner': {
        'type': 'LocalRunner',
        'max_workers': 4,       # 并发数（根据API限制调整）
        'retry': 2,             # 重试次数
    }
}

print(f"🚀 完整评测配置加载成功！")
print(f"📊 评测模型: {[model['abbr'] for model in models]}")
print(f"📁 CEval 科目数: {len(ceval_datasets)}")
print(f"📁 MMLU 科目数: {len(mmlu_datasets)}")
print(f"📚 总数据集数: {len(datasets)}")
print(f"💾 工作目录: {work_dir}")
print(f"⚡ 并发工作数: {eval_config['runner']['max_workers']}")
print("⏰ 预计完成时间: 6-24小时")
print("=" * 50)
