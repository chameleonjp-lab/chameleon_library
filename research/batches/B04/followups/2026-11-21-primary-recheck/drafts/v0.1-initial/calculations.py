"""刊行値から行う四則計算。原データの統計再解析ではない。"""
from math import pi, sqrt

def acuity(distance_mm, density_per_mm2, gain):
    return (2 * pi * distance_mm / 360) * gain * sqrt(density_per_mm2) / 2

def main():
    print("2015年、各解析が7個体なら重なる個体の範囲", max(0, 7 + 7 - 13), min(7, 7, 5))
    print("2015年、分岐全試行の非収束／解析内の非収束", 63 - 40, 23 - 15)
    print("2017年、密度は報告された下限の参照値。実際の密度ではない")
    for stage, distance in (("成熟", 6.5), ("幼体", 2.5)):
        for density in (13000, 11000):
            baseline = acuity(distance, density, 1)
            adjusted = acuity(distance, density, 1.15)
            print(f"{stage} {density} 補正なし {baseline:.4f} 補正あり {adjusted:.4f}")
    print("2023年、第1報内の両実験参加個体", 11 + 12 - 15)
    print("接触による振動、学位版／刊行版", 176 + 9, 156 + 8)
    print("対面2条件の試行数、学位版／刊行版", 42 + 44, 40 + 42)
    print("対面試行のうち振動あり（%）、学位版／刊行版", round(100 * 27 / 86, 1), round(100 * 25 / 82, 1))

if __name__ == "__main__":
    main()
