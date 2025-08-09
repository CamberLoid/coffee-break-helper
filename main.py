# 所以应该是：新增 Topics 且正在使用中；已经删除的不算；

from git import Repo
import pytoml
from typing import List



def get_all_files(
        path: str = "../aosc-os-abbs/"
) -> list:
    repo = Repo(path)
    _topics = repo.git.ls_files("topics").splitlines()
    commits = list(repo.iter_commits("stable", paths=_topics, since="2025-07-01", until="2025-08-01"))

    commits.reverse()

    topics:List[str] = []

    for c in commits:
        for d in c.parents[0].diff(c):
            if d.b_path.startswith("topics"):
                topics.append(path + d.b_path)
    
    #topics = set(topics)

    return topics


def generate_updates(topics: List[str]):
    message = ""
    for topic in topics:
        entry = "- "
        with open(topic) as f:
            t = pytoml.load(f)
            if t.get("security", None) == True:
                entry = entry + "**【安全更新】** "
            entry = entry + f"""{t["name"].get("zh_CN",t["name"].get("default"))}：{t["caution"].get("zh_CN",t["caution"].get("default"))} 
"""
            message = message + entry
    return message
            


if __name__ == "__main__":
    print(generate_updates(get_all_files()))
