class Employee:
    def __init__(self, name, base):
        self.name = name
        self.base = base

    def total(self):
        return self.base


class TeamLead(Employee):
    def __init__(self, name, base, team_size):
        super().__init__(name, base)
        self.team_size = team_size

    def total(self):
        return super().total() + self.team_size * 200


class Manager(TeamLead):
    def __init__(self, name, base, team_size, allowance):
        super().__init__(name, base, team_size)
        self.allowance = allowance

    def total(self):
        return super().total() + self.allowance


if __name__ == '__main__':
    staff = [Employee('Ali', 5000), TeamLead('Mona', 7000, 4), Manager('Omar', 9000, 6, 3000)]

    payroll = 0
    for e in staff:
        print(f"{e.name} = {e.total()}")
        payroll += e.total()

    print(f"Payroll = {payroll}")

    ranked = sorted(staff, key=lambda e: e.total(), reverse=True)
    print(f"Top = {ranked[0].name}")
