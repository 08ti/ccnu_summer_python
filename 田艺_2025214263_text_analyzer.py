import re

class TextAnalyzer:
    """
    一个简单的文本分析技能 (Skill)
    功能：统计单词数、句子数、平均句长以及词汇丰富度。
    """

    def __init__(self, text):
        self.text = text
        # 使用正则表达式分割单词，忽略标点符号
        self.words = re.findall(r'\b\w+\b', text.lower())
        # 简单的句子分割（基于 . ! ?）
        self.sentences = re.split(r'[.!?]+', text)
        # 过滤掉空字符串
        self.sentences = [s for s in self.sentences if s.strip()]

    def get_word_count(self):
        """获取单词总数"""
        return len(self.words)

    def get_sentence_count(self):
        """获取句子总数"""
        return len(self.sentences)

    def get_average_word_length(self):
        """计算平均单词长度"""
        if not self.words:
            return 0
        total_length = sum(len(word) for word in self.words)
        return round(total_length / len(self.words), 2)

    def get_vocabulary_richness(self):
        """计算词汇丰富度 (唯一单词数 / 总单词数)"""
        if not self.words:
            return 0
        unique_words = set(self.words)
        return round(len(unique_words) / len(self.words), 2)

    def analyze(self):
        """打印完整的分析报告"""
        print("--- 文本分析报告 ---")
        print(f"原文片段: {self.text[:50]}...")
        print(f"总单词数: {self.get_word_count()}")
        print(f"总句子数: {self.get_sentence_count()}")
        print(f"平均单词长度: {self.get_average_word_length()}")
        print(f"词汇丰富度: {self.get_vocabulary_richness()} (越接近1越丰富)")
        print("--------------------")

# --- 主程序入口 ---
if __name__ == "__main__":
    sample_text = """
    Python is a powerful programming language. It is widely used in AI and data science.
    Learning Python is fun! Do you agree? I think so.
    Artificial Intelligence is changing the world rapidly.
    """

    # 实例化分析器并运行
    analyzer = TextAnalyzer(sample_text)
    analyzer.analyze()