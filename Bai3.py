#Phân tích:
# 1. Sơ đồ cấu trúc
# Champion (ABC)
# │
# ├── Warrior
# │
# └── Mage
# Champion là lớp trừu tượng chứa các thuộc tính và phương thức chung.
# Warrior và Mage kế thừa từ Champion, bổ sung thuộc tính riêng và cài đặt calculate_skill_damage().
# 2. Phân tích Đa hình (Polymorphism)

# Mỗi lớp (Warrior, Mage) đều ghi đè phương thức calculate_skill_damage() theo công thức riêng.

# Warrior: base_atk * 2 + shield_bonus
# Mage: base_atk * ability_power

# Nhờ đó, chương trình chỉ cần gọi:

# champion.calculate_skill_damage()

# mà không cần biết đối tượng thuộc hệ nào. Sau này nếu thêm Assassin hoặc Ranger, chỉ cần ghi đè phương thức này mà không phải sửa các phần còn lại của chương trình.

# 3. Phân tích Nạp chồng toán tử (__add__)

# Phương thức __add__() được dùng để cộng điểm chiến lực.

# Nếu cộng với một Champion, trả về tổng chiến lực của hai tướng.
# Nếu cộng với một số (int hoặc float), trả về số đó cộng với chiến lực của tướng.

# Ví dụ:

# total = 0
# for champion in team:
#     total = total + champion

# Nhờ hỗ trợ cộng với số nên có thể cộng dồn chiến lực đội hình một cách thuận tiện

#Phần code:
from abc import ABC, abstractmethod
class Champion(ABC):
    """Lớp trừu tượng mô tả một quân cờ."""
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100
    @abstractmethod
    def calculate_skill_damage(self):
        """Tính sát thương kỹ năng."""
        pass

    def get_combat_power(self):
        """Tính chiến lực."""
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """Nạp chồng toán tử +."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return other + self.get_combat_power()
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        """So sánh chiến lực."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):
    """Lớp Warrior."""

    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """Lớp Mage."""

    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]


def show_pool():
    print("\n--- DANH SÁCH QUÂN CỜ ---")
    print(
        f"{'Mã':<8}{'Tên':<22}{'Hệ':<10}"
        f"{'HP':<8}{'ATK':<8}{'Chỉ số riêng':<20}{'Chiến lực'}"
    )

    for c in champion_pool:
        if isinstance(c, Warrior):
            info = f"Armor: {c.shield_bonus}"
            role = "Warrior"
        else:
            info = f"Mana: {c.ability_power}"
            role = "Mage"

        print(
            f"{c.champion_id:<8}"
            f"{c.name:<22}"
            f"{role:<10}"
            f"{c.base_hp:<8}"
            f"{c.base_atk:<8}"
            f"{info:<20}"
            f"{c.get_combat_power():.0f}"
        )


def input_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Vui lòng nhập số!")


def add_champion():

    role = input("1-Warrior | 2-Mage: ")

    champion_id = input("Mã tướng: ")

    for c in champion_pool:
        if c.champion_id == champion_id:
            print("Mã tướng đã tồn tại!")
            return

    name = input("Tên: ")
    hp = int(input_number("HP: "))
    atk = int(input_number("ATK: "))

    if role == "1":
        armor = int(input_number("Armor: "))
        champion_pool.append(
            Warrior(champion_id, name, hp, atk, armor)
        )

    elif role == "2":
        ap = input_number("Ability Power: ")
        champion_pool.append(
            Mage(champion_id, name, hp, atk, ap)
        )

    else:
        print("Lựa chọn không hợp lệ.")
        return

    print("Thêm tướng thành công!")


def find_by_id(champion_id):
    for c in champion_pool:
        if c.champion_id == champion_id:
            return c
    return None


def compare():
    id1 = input("Nhập mã tướng 1: ")
    id2 = input("Nhập mã tướng 2: ")

    c1 = find_by_id(id1)
    c2 = find_by_id(id2)

    if c1 is None:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if c2 is None:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"{c1.champion_id} | {c1.name} | "
        f"Chiến lực: {c1.get_combat_power():.0f}"
    )

    print(
        f"{c2.champion_id} | {c2.name} | "
        f"Chiến lực: {c2.get_combat_power():.0f}"
    )

    if c1 > c2:
        print(f"{c1.name} mạnh hơn!")
    else:
        print(f"{c2.name} mạnh hơn!")


def total_power():

    ids = input("Nhập danh sách mã: ").split(",")

    total = 0

    print("\nĐội hình:")

    for code in ids:

        code = code.strip()

        champion = find_by_id(code)

        if champion is None:
            print(f"Mã tướng {code} không hợp lệ, bỏ qua!")
            continue

        print(
            f"{champion.champion_id} - "
            f"{champion.name} : "
            f"{champion.get_combat_power():.0f}"
        )

        total += champion

    print(f"\nTổng chiến lực: {total:.0f}")


def menu():

    while True:

        print("\n===== RIKKEI RPG =====")
        print("1. Xem bể tướng")
        print("2. Thêm tướng")
        print("3. So sánh 2 tướng")
        print("4. Tính tổng chiến lực")
        print("5. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            show_pool()

        elif choice == "2":
            add_champion()

        elif choice == "3":
            compare()

        elif choice == "4":
            total_power()

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    menu()