def count_words_in_text():
    print("请输入一段文本，我将帮你统计单词数量：")
    text = input()
    words = text.split()
    word_count = len(words)
    print(f"这段文本中共有{word_count}个单词。")

if __name__ == "__main__":
    count_words_in_text()
