# 📚 DSA & LeetCode Mastery Journey

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&width=600&lines=Data+Structures+%26+Algorithms;LeetCode+Problem+Solver;Python+%7C+NeetCode+150;Building+Problem-Solving+Muscle" alt="Typing SVG" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=white" alt="LeetCode"/>
  <img src="https://img.shields.io/badge/NeetCode-000000?style=for-the-badge&logo=neetcode&logoColor=white" alt="NeetCode"/>
  <img src="https://img.shields.io/badge/DSA-Advanced-00C7B7?style=for-the-badge&logo=codeforces&logoColor=white" alt="DSA"/>
  <img src="https://img.shields.io/badge/VSCode-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="VSCode"/>
</p>

---

## 🌟 About This Repository

Welcome to my **Data Structures & Algorithms** journey! This is where I:

- 🧠 **Learn** core DSA concepts from the ground up
- ⚔️ **Solve** LeetCode problems following the **NeetCode 150** roadmap
- ✍️ **Document** my thought process and solutions
- 📈 **Track** my progress and growth as a problem solver

> *"The only way to get better at solving problems is to solve problems."*

---

## 🗺️ Roadmap Progress

Following the **[NeetCode 150](https://neetcode.io/practice)** structured roadmap:

### ✅ Arrays & Hashing

| # | Problem | Solution | Difficulty | Status |
|:-:|:--------|:--------:|:----------:|:------:|
| 1 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | [Solution](./Neetcode/contains_duplicate.py) | 🟢 Easy | ✅ |
| 2 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | [Solution](./Neetcode/valid_anagram.py) | 🟢 Easy | ✅ |
| 3 | [Two Sum](https://leetcode.com/problems/two-sum/) | [Solution](./Neetcode/two_sum.py) | 🟢 Easy | ✅ |
| 4 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | [Solution](./Neetcode/group_anagram.py) | 🟡 Medium | ✅ |

**Progress:** `4 / 150` problems solved 🎯

---

## 📂 Repository Structure

```
📦 DSA/
 ┣ 📂 Learning/                 # Core concept exploration
 ┃ ┗ 📜 arrays.py               # Array fundamentals & patterns
 ┣ 📂 Neetcode/                 # NeetCode 150 problem solutions
 ┃ ┣ 📜 contains_duplicate.py   # Problem #1 - Has duplicate checker
 ┃ ┣ 📜 valid_anagram.py        # Problem #2 - Anagram detection
 ┃ ┣ 📜 two_sum.py              # Problem #3 - Pair sum finder
 ┃ ┗ 📜 group_anagram.py        # Problem #4 - Anagram grouping
 ┗ 📜 README.md                 # You are here! 🎉
```

---

## 🧩 Solutions at a Glance

### 1️⃣ Contains Duplicate
> **Problem:** Given an integer array `nums`, return `true` if any value appears at least twice.

```python
def hasDuplicate(nums):
    unique = set(nums)
    return len(unique) != len(nums)
```
**Approach:** Convert to set and compare lengths — O(n) time, O(n) space.

---

### 2️⃣ Valid Anagram
> **Problem:** Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`.

```python
def isAnagram(s, t):
    if len(s) != len(t):
        return False
    s_freq, t_freq = {}, {}
    for i in range(len(s)):
        s_freq[s[i]] = 1 + s_freq.get(s[i], 0)
        t_freq[t[i]] = 1 + t_freq.get(t[i], 0)
    for key in s_freq:
        if s_freq[key] != t_freq[key]:
            return False
    return True
```
**Approach:** Frequency counter (hash map) — O(n) time, O(k) space.

---

### 3️⃣ Two Sum
> **Problem:** Return indices of two numbers that add up to a target.

```python
def twoSum(nums, target):
    seen = {}
    for i in range(len(nums)):
        if target - nums[i] in seen:
            return {i, seen[target - nums[i]]}
        else:
            seen[nums[i]] = i
```
**Approach:** Hash map for O(1) lookups — O(n) time, O(n) space.

---

### 4️⃣ Group Anagrams
> **Problem:** Group strings that are anagrams of each other.

```python
def groupAnagrams(strs):
    res = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord("a")] += 1
        res[tuple(count)].append(s)
    return list(res.values())
```
**Approach:** Character-count encoding as tuple key — O(n × k) time, O(n × k) space.

---

## 🛠️ Technologies & Tools

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original-wordmark.svg" width="60" height="60" alt="Python" style="margin: 0 15px;"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original-wordmark.svg" width="60" height="60" alt="VS Code" style="margin: 0 15px;"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original-wordmark.svg" width="60" height="60" alt="Git" style="margin: 0 15px;"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original-wordmark.svg" width="60" height="60" alt="GitHub" style="margin: 0 15px;"/>
</p>

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/yourusername/DSA.git
cd DSA

# Run any solution
python Neetcode/two_sum.py
python Learning/arrays.py
```

---

## 📚 Resources

| Resource | Link |
|:---------|:----:|
| 📖 NeetCode Roadmap | [neetcode.io/practice](https://neetcode.io/practice) |
| 🏆 LeetCode | [leetcode.com](https://leetcode.com) |
| 🎓 Python Docs | [docs.python.org](https://docs.python.org/3/) |
| 📺 NeetCode YouTube | [youtube.com/@NeetCode](https://youtube.com/@NeetCode) |

---

## 🎯 Goals

- [x] **Arrays & Hashing** — 4 / 9 problems ✅
- [ ] **Two Pointers** — 0 / 5 problems 🔜
- [ ] **Sliding Window** — 0 / 6 problems 🔜
- [ ] **Stack** — 0 / 7 problems 🔜
- [ ] **Binary Search** — 0 / 8 problems 🔜
- [ ] **Linked List** — 0 / 11 problems 🔜
- [ ] **Trees** — 0 / 15 problems 🔜
- [ ] **... and more!**

---

<div align="center">
  
  **⭐ Star this repo if you find it helpful!**
  
  <sub>Built with 💙 and Python • Always a work in progress</sub>
  
</div>

