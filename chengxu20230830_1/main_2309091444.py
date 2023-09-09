"""
系统常量：每次迭代的时间间隔（步长）

加载配置文件
由配置文件的参数计算：
    1. 初始升力系数
    2. 初始阻力系数
    3. 初始推力
    4. 初始阻力
    5. 初始速度
    6. 初始高度
    7. ...

准备状态变量：
    1. step = 0
    2. 用于记录"升力系数"的列表 = ...
    3. 用于记录"阻力系数"的列表 = ...
    4. 用于记录"推力"的列表 = 计算推力(初始值)
    5. 用于记录"阻力"的列表 = ...
    6. 用于记录"速度"的列表 = ...
    7. 用于记录"高度"的列表 = ...
    8. 用于记录"温度"的列表 = ...

while True
    当次迭代的速度 = 计算速度(速度, 高度, 温度)
    当次迭代的高度 = 计算高度(速度, 高度, 温度)
    当次迭代的温度 = 计算温度(速度, 高度, 温度)
    当次迭代的飞行的距离 = 当次迭代的速度 * 当次迭代的时间间隔
    当次迭代的推力 = 计算推力(当次迭代的速度, 当次迭代的高度, 当次迭代的温度)
    当次迭代的阻力 = 计算阻力(当次迭代的速度, 高度, 温度)
    当次迭代的升力系数 = 计算升力系数(当次迭代的速度, 高度, 温度)
    ...

    -----
    升力系数.append(当次迭代的升力系数)
    阻力系数.append(当次迭代的阻力系数)
    推力.append(当次迭代的推力)
    阻力.append(当次迭代的阻力)
    飞行的距离.append(当次迭代的飞行的距离)

    已经飞行的距离 = sum(速度) * len(速度) * 迭代的时间间隔

    if 已经飞行的距离 > 目标距离:
        break

    step += 1
"""
import json

from configurations import Configurations

"""
温度：list
地势高低：list
推力：list
阻力：list
ROCD：list
燃油流量：list
真空速：list
耗油量: list
飞机重量: list

总飞行时间: number
"""

import math

T0 = 288.15
p0 = 101325
rho0 = 1.225  # ρ,飞机任一飞行高度层的大气密度，[kg/m3]
a0 = 340.294
kappa = 1.4  # κ,空气绝热指数
R = 287.05287
g0 = 9.80665
beta_T = -0.0065
mu = (kappa - 1) / kappa
step_interval = 1  # 步长


def get_temperature(delta_T, Hp):
    return T0 + delta_T + beta_T * min(Hp, 11000)


def get_pressure(T, delta_T):
    return p0 * ((T - delta_T) / T0) ** (-g0 / (beta_T * R))


def get_delta_T(config):
    return config.standard_msl_temperature() - T0


def get_density(p, T):
    return p / (R * T)


def get_a(T):
    return (kappa * R * T) ** 0.5


def get_gravity(mass):
    return mass * g0


def get_TAS(config, a):
    return config.constant_mach_number * a


def get_CAS(p, density, TAS):
    CAS = pow(((2 / mu) * (p0 / rho0) * (
            ((1 + p / p0 * (((1 + mu / 2 * density / p * pow(TAS, 2)) ** (1 / mu)) - 1)) ** mu) - 1)), 0.5)
    return CAS


def get_Cl(m, p, Ma, S, bank_angle):
    Cl = m * g0 / (0.7 * p * pow(Ma, 2) * S * math.cos(bank_angle))
    return Cl


def Cd(performance_file, Cl):
    Cd = performance_file['CD0_CR'] + performance_file['CD2_CR'] * pow(Cl, 2)
    return Cd


def Drag(p, Ma, S, Cd):
    return 0.7 * p * pow(Ma, 2) * S * Cd


def Thr_maxclimb_ISA(performance_file, Hp):
    thr_maxclimb_isa = performance_file['C_Tc1'] * (
                1 - Hp / 0.3048 / performance_file['C_Tc2'] + performance_file['C_Tc3'] * pow(Hp, 2))
    return thr_maxclimb_isa


def Thr_maxclimb(thr_maxclimb_isa, performance_file, delta_T):
    thr_maxclimb = thr_maxclimb_isa * (1 - performance_file['C_Tc5'] * (delta_T - performance_file['C_Tc4']))
    return thr_maxclimb


def Thr_maxcruise(performance_file, thr_maxclimb):
    thr_maxcruise = performance_file['C_Tcr'] * thr_maxclimb
    return thr_maxcruise


class MainHandler:
    PERFORMANCE_PATH = "./performance"

    def __init__(self, json_file, ini_file):
        with open(json_file, "r", encoding="utf-8") as json_file:
            self.performance_file = json.load(json_file)

        self.config = Configurations(ini_file)

        self.delta_T = self.config.standard_msl_temperature - T0

        # 由配置文件的参数计算
        self.temperature = [0]
        self.Hp = [0]
        self.Drag = [0]
        self.Thrust = [0]
        self.ROCD = [0]
        self.fuel = [0]
        self.TAS = [0]
        self

        self._energy = ...

    def get_speed(
            self,
    ):
        ...

    def run(self):  # method / function
        self.prepare_status_variables()

        while True:
            """
            当次迭代的飞行的距离 = 速度 * 当次迭代的时间间隔
            当次迭代的推力 = 计算推力(速度, 高度, 温度)
            当次迭代的阻力 = 计算阻力(速度, 高度, 温度)
            当次迭代的升力系数 = 计算升力系数(速度, 高度, 温度)
            ...
            -----
            升力系数.append(当次迭代的升力系数)
            阻力系数.append(当次迭代的阻力系数)
            推力.append(当次迭代的推力)
            阻力.append(当次迭代的阻力)
            飞行的距离.append(当次迭代的飞行的距离)
            已经飞行的距离 = sum(速度) * len(速度) * 迭代的时间间隔
            if 已经飞行的距离 > 目标距离:
                break
            step += 1
            """

    def prepare_status_variables(self):
        ...


if __name__ == "__main__":
    handlerOfA320 = MainHandler("./performance/A320.json", "config.ini")
