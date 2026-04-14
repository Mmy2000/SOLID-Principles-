# 📘 SOLID Principles in Software Engineering

A clean and maintainable codebase is built on strong design principles. One of the most important sets of principles is **SOLID**.

SOLID is an acronym that represents five design principles that help developers write scalable, maintainable, and flexible code.

---

# 🔤 What is SOLID?

| Letter | Principle |
|------|----------|
| S | Single Responsibility Principle |
| O | Open/Closed Principle |
| L | Liskov Substitution Principle |
| I | Interface Segregation Principle |
| D | Dependency Inversion Principle |

---

# 🧱 1. Single Responsibility Principle (SRP)

👉 A class should have **only one reason to change**.

### ❌ Bad Example
```python
class TaskService:
    def create_task(self):
        pass

    def send_email(self):
        pass
```

### ✅ Good Example
```python
class TaskService:
    def create_task(self):
        pass

class EmailService:
    def send_email(self):
        pass
```

✔️ Each class has a single responsibility.

---

# 🔓 2. Open/Closed Principle (OCP)

👉 Software entities should be **open for extension but closed for modification**.

### ❌ Bad Example
```python
class Payment:
    def pay(self, method):
        if method == "card":
            pass
        elif method == "paypal":
            pass
```

### ✅ Good Example
```python
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CardPayment(Payment):
    def pay(self):
        pass

class PaypalPayment(Payment):
    def pay(self):
        pass
```

✔️ You can add new payment methods without modifying existing code.

---

# 🔄 3. Liskov Substitution Principle (LSP)

👉 Subclasses should be able to replace their base class without breaking the program.

### ❌ Bad Example
```python
class Bird:
    def fly(self):
        pass

class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins can't fly")
```

### ✅ Good Example
```python
class Bird:
    pass

class FlyingBird(Bird):
    def fly(self):
        pass

class Penguin(Bird):
    pass
```

✔️ No unexpected behavior when substituting classes.

---

# 🧩 4. Interface Segregation Principle (ISP)

👉 Clients should not be forced to depend on methods they do not use.

### ❌ Bad Example
```python
class Worker:
    def work(self): pass
    def eat(self): pass
```

### ✅ Good Example
```python
class Workable:
    def work(self): pass

class Eatable:
    def eat(self): pass
```

✔️ Interfaces are small and specific.

---

# 🔌 5. Dependency Inversion Principle (DIP)

👉 High-level modules should not depend on low-level modules. Both should depend on abstractions.

### ❌ Bad Example
```python
class MySQLDatabase:
    def connect(self): pass

class App:
    def __init__(self):
        self.db = MySQLDatabase()
```

### ✅ Good Example
```python
class Database(ABC):
    @abstractmethod
    def connect(self): pass

class MySQLDatabase(Database):
    def connect(self): pass

class App:
    def __init__(self, db: Database):
        self.db = db
```

✔️ You can switch database without changing the app.

---

# 🚀 Why SOLID Matters

- Easier to maintain
- Easier to extend
- Better testability
- Cleaner architecture
- Reduced bugs

---

# 🧠 Summary

SOLID helps you write code that is:

✔️ Clean  
✔️ Scalable  
✔️ Maintainable  
✔️ Flexible  

---

# 💡 Pro Tip

> Always think: "Can I change this without breaking other parts?"

If the answer is **no**, you probably need SOLID.

---

# 👨‍💻 Author

Mahmoud Yousef

