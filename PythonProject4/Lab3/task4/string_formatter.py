class StringFormatter:
    def __init__(self, separators=None):
        if separators is None:
            self.separators = [' ']
        else:
            self.separators = separators

    def _split_words(self, text):
        words = []
        current_word = ""

        for char in text:
            if char in self.separators:
                if current_word:
                    words.append(current_word)
                    current_word = ""
            else:
                current_word += char

        if current_word:
            words.append(current_word)

        return words

    def _join_words(self, words, original_text=None):
        return ' '.join(words)

    def remove_short_words(self, text, n):
        words = self._split_words(text)
        filtered_words = [word for word in words if len(word) >= n]
        return self._join_words(filtered_words, text)

    def replace_digits_with_star(self, text):
        result = []
        for char in text:
            if char.isdigit():
                result.append('*')
            else:
                result.append(char)
        return ''.join(result)

    def insert_spaces_between_chars(self, text):
        return ' '.join(text)

    def sort_words_by_length(self, text):
        words = self._split_words(text)
        words.sort(key=len)
        return self._join_words(words, text)

    def sort_words_alphabetically(self, text):
        words = self._split_words(text)
        words.sort()
        return self._join_words(words, text)