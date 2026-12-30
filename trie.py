"""
Trie (Prefix Tree) implementation in Python.

This mirrors the original JavaScript trie used by the spell-checker project:
insert, exact search, prefix checks, autocomplete suggestions, misspelling
suggestions, and helper data for visualization.

Time complexity:
  insert(word)       -> O(n), n = word length
  search(word)       -> O(n)
  starts_with(prefix)-> O(m), m = prefix length
  suggest_words(...) -> O(m + k), k = visited matching nodes
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, TypedDict


@dataclass
class TrieNode:
    children: Dict[str, "TrieNode"] = field(default_factory=dict)
    is_end_of_word: bool = False
    word: Optional[str] = None


class SearchPathItem(TypedDict, total=False):
    char: str
    label: str
    depth: int
    isEnd: bool
    failed: bool


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()
        self.word_count = 0

    def insert(self, word: str) -> None:
        """Insert a word into the trie."""
        normalized = self._normalize(word)
        if not normalized:
            return

        node = self.root
        for char in normalized:
            node = node.children.setdefault(char, TrieNode())

        if not node.is_end_of_word:
            self.word_count += 1

        node.is_end_of_word = True
        node.word = normalized

    def insert_many(self, words: Iterable[str]) -> None:
        """Insert multiple words."""
        for word in words:
            self.insert(word)

    def search(self, word: str) -> bool:
        """Return True when the exact word exists in the trie."""
        node = self._traverse(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """Return True when at least one word starts with the prefix."""
        return self._traverse(prefix) is not None

    def suggest_words(self, prefix: str, limit: int = 10) -> List[str]:
        """Return words that start with prefix, sorted by character path."""
        normalized = self._normalize(prefix)
        node = self._traverse(normalized)
        if node is None or limit <= 0:
            return []

        suggestions: List[str] = []
        self._collect_words(node, suggestions, limit)
        return suggestions

    def get_suggestions(self, word: str, limit: int = 8) -> List[str]:
        """Return likely corrections using prefix search plus edit distance."""
        normalized = self._normalize(word)
        if not normalized or limit <= 0:
            return []

        prefix_suggestions = self.suggest_words(normalized[:3], limit * 2)
        scored = [
            (candidate, self._levenshtein(normalized, candidate))
            for candidate in prefix_suggestions
        ]
        scored = [item for item in scored if item[1] <= 3]
        scored.sort(key=lambda item: item[1])

        unique: List[str] = []
        seen = set()
        for candidate, _distance in scored:
            if candidate not in seen:
                unique.append(candidate)
                seen.add(candidate)
            if len(unique) >= limit:
                break

        return unique

    def get_search_path(self, word: str) -> dict:
        """Return character traversal details for visualization."""
        normalized = self._normalize(word)
        path: List[SearchPathItem] = [{"char": "ROOT", "label": "Root", "depth": 0}]
        node = self.root

        for index, char in enumerate(normalized):
            if char not in node.children:
                path.append(
                    {
                        "char": char,
                        "label": char.upper(),
                        "depth": index + 1,
                        "failed": True,
                    }
                )
                return {"path": path, "found": False, "failIndex": index}

            node = node.children[char]
            path.append(
                {
                    "char": char,
                    "label": char.upper(),
                    "depth": index + 1,
                    "isEnd": node.is_end_of_word,
                }
            )

        return {
            "path": path,
            "found": node.is_end_of_word,
            "failIndex": -1 if node.is_end_of_word else len(normalized),
        }

    def get_tree_structure(self, max_depth: int = 4) -> dict:
        """Return a nested dictionary representation of the trie."""

        def build(node: TrieNode, char: str = "", depth: int = 0) -> dict:
            result = {
                "char": char or "ROOT",
                "isEnd": node.is_end_of_word,
                "word": node.word,
                "children": [],
            }

            if depth >= max_depth:
                return result

            for child_char, child_node in node.children.items():
                result["children"].append(build(child_node, child_char, depth + 1))

            return result

        return build(self.root)

    def get_size(self) -> int:
        return self.word_count

    # Compatibility aliases matching the original JavaScript method names.
    insertMany = insert_many
    startsWith = starts_with
    suggestWords = suggest_words
    getSuggestions = get_suggestions
    getSearchPath = get_search_path
    getTreeStructure = get_tree_structure
    getSize = get_size

    def _traverse(self, text: str) -> Optional[TrieNode]:
        normalized = self._normalize(text)
        node = self.root

        for char in normalized:
            if char not in node.children:
                return None
            node = node.children[char]

        return node

    def _collect_words(self, node: TrieNode, results: List[str], limit: int) -> None:
        if len(results) >= limit:
            return

        if node.is_end_of_word and node.word:
            results.append(node.word)

        for char in sorted(node.children):
            if len(results) >= limit:
                break
            self._collect_words(node.children[char], results, limit)

    @staticmethod
    def _normalize(text: str) -> str:
        if not isinstance(text, str):
            return ""
        return text.lower().strip()

    @staticmethod
    def _levenshtein(a: str, b: str) -> int:
        previous = list(range(len(b) + 1))

        for i, char_a in enumerate(a, start=1):
            current = [i]
            for j, char_b in enumerate(b, start=1):
                cost = 0 if char_a == char_b else 1
                current.append(
                    min(
                        previous[j] + 1,
                        current[j - 1] + 1,
                        previous[j - 1] + cost,
                    )
                )
            previous = current

        return previous[-1]


if __name__ == "__main__":
    trie = Trie()
    trie.insert_many(["apple", "apply", "application", "cat", "trie"])

    print("Search 'apple':", trie.search("apple"))
    print("Search 'appl':", trie.search("appl"))
    print("Prefix 'app':", trie.starts_with("app"))
    print("Suggestions for 'app':", trie.suggest_words("app"))
    print("Corrections for 'appl':", trie.get_suggestions("appl"))
