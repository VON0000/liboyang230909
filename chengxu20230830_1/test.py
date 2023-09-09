# -*- coding: utf-8 -*-
# @Time : 2023/8/29 10:56
# @Author : Ludovic Li
# @Email : 13194626867@163.com
# @File : test.py
# @Project : chengxu20230828


# T = [0, 1, 2]
# p = [100, 200, 300]
# density = [0.1, 0.2, 0.3]
# data = {'T': T, 'p': p, 'density': density}
# print(data['p'][2])


class SiaeStudent:
    YEAR = 7

    def __init__(self, name):
        self.name = name


student1 = SiaeStudent("张三")
print(student1.YEAR)
print(SiaeStudent.YEAR)
