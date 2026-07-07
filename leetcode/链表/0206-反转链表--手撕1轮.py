# 206反转链表

# 题目要求 https://leetcode.cn/problems/reverse-linked-list/description/?envType=study-plan-v2&envId=top-100-liked
# 给你单链表的头节点 head ，请你反转链表，并返回反转后的链表.

# 我的理解：首先就是题目已经提供单链表的头节点 head 这里的基本知识点是

# 知识点1:单链表
#   就是一串节点对象靠next里存的地址单向串起来 并不存在一个"链表容器"
#   整条链分布式地存在各个节点的next格子里 head只是握着入口的把手
#   特点是只能从头往后走不能回头 插入删除O(1) 但想访问第i个必须走i步O(n)
#   对比数组: 数组是连续内存 随机访问O(1) 插删要搬家O(n) 两者互补

# 知识点2:节点怎么去理解
#   一个节点=一个对象=内存里的一个房间 里面就两个格子
#   val格子存值 next格子存下一个节点的地址(不是存下一个值!)
#   变量(head/cur/pre)都不是节点本身 只是写着房间地址的便签
#   便签可以随便抄(cur=head) 抄完还是同一个房间 不会复制

# 知识点3:链表的断开和反转
#   改cur.next = 改房间里的格子 = 改对象本身 所有指着这个节点的人都看得到
#   断开: next格子写None  反转: next格子从下家地址改成上家地址
#   铁律: 改next之前必须先有人记住后面的路 不然后半条链永远失联
#   (tmp版用tmp记 搬牌版靠remaining提前走一步记 本质是同一条保命规则)


# 本地运行须知: LeetCode网页环境帮你做了两件事 本地要自己补上
#   1. from typing import Optional
#   2. 真正定义ListNode类(网页上是注释 因为平台已经定义好了)
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        pre = None # 一开始先初始None值
        cur = head # 先把整个单链表拿到

        while cur:
            tmp = cur.next # 这里在反向链表之前 先把正向链表的下一段内容存下来
            cur.next = pre # 这一步就相当于把当前节点反转了 第一个节点的值不变 但指向的内容反转到了pre的内容
            pre = cur # 这里的pre就是反转的内容了
            cur = tmp # 这个时候cur变成之前保存好的下一段内容

            # 整个一次反转的逻辑是 先保存好当前节点后面的内容 然后把cur下一段内容反转接到pre内容上面 然后pre更新为已经反转的内容
            # 然后cur又更新为下一个要反转的内容
        return pre

# 先自己写了一轮


# 注意: 原来这里第二个类也叫Solution 类名也是便签 同名等于换便签
#       第一版会被静默覆盖 所以改名SolutionV2 两版才能各自测试
class SolutionV2:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = None           # 新链(已反转部分)的头,初始为空
        remaining = head          # 旧链(待处理部分)的头

        while remaining is not None:
            node = remaining          # 本轮要搬运的节点,单独命名
            remaining = remaining.next  # 旧链先前移一步(先挪,后面才不丢)
            node.next = new_head      # 把这个节点接到新链的最前面
            new_head = node           # 新链的头更新为它

        return new_head


# ---------- 本地测试 两版都要过 ----------
def build(vals):
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    for s in (Solution(), SolutionV2()):
        assert to_list(s.reverseList(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
        assert to_list(s.reverseList(build([1, 2]))) == [2, 1]
        assert to_list(s.reverseList(build([1]))) == [1]
        assert s.reverseList(None) is None
        print(type(s).__name__, "全部通过")
