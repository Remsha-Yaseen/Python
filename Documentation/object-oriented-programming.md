
# Python Object-Oriented Programming:
--------------

## 1. Core OOP Pillars & Encapsulation
* **Four Pillars**: Encapsulation, Inheritance, Polymorphism, and Abstraction.
* **Encapsulation**: Bundling data (attributes) and behavior (methods) into a single class while hiding internal state behind a controlled interface.
* **Underscore Conventions & Name Mangling**:
  * Single leading underscore (`_attr`): Convention signaling internal/protected use; not enforced by Python.
  * Double leading underscore (`__attr`): Triggers **name mangling**, rewriting `__attr` to `_ClassName__attr` to prevent accidental collisions in subclasses.

## 2. Properties & Decorators
* **Decorators**: Functions/callables that wrap or modify functions or classes without altering their core code (`@decorator_name`).
* **`@property`, `@<prop>.setter`, `@<prop>.deleter`**:
  * Turns methods into attribute-like accessors (`obj.prop`), running validation or custom logic during reads, writes, or deletions.
  * Inside a setter, write to the backing attribute (e.g., `self._radius = value`), not `self.radius`, to avoid a `RecursionError`.

## 3. Inheritance & Polymorphism
* **Single & Multiple Inheritance**: Child classes inherit from one (`class Child(Parent):`) or multiple (`class GrandChild(Parent, Child):`) parent classes; use `super()` to invoke parent methods or extend behavior.
* **Polymorphism**: Different classes expose the same method name with class-specific implementations, including inheritance-based overriding.

## 4. Abstraction & Abstract Base Classes (`abc`)
* **Abstraction**: Hiding complex internals behind clean interfaces.
* **`ABC` & `@abstractmethod`**: Abstract base classes define required methods via `@abstractmethod`. Subclasses must implement all abstract methods before they can be instantiated (and can still call default logic via `super()`).

## 5. Representations, Type Checks, Exceptions & Type Hints
* **`__repr__` & `!r`**: `__repr__` provides a developer-facing string representation (ideally valid constructor syntax). Using `!r` inside f-strings (`f'{val!r}'`) applies `repr()` safely to handle quotes and escapes.
* **Docstrings & Type Checks**: Triple-quoted strings as the first statement document classes/functions. `isinstance(obj, cls)` checks inheritance hierarchies, whereas `type(obj) is cls` / `==` checks exact class match.
* **Contextual Custom Exceptions**: Subclass `Exception`, pass `message` to `super().__init__(message)`, and attach extra attributes (such as the offending object) for debugging.
* **Type Hints**: Optional static annotations (`param: str`, `-> None`, `list[DiscountStrategy]`) that document expected types without runtime enforcement.
