# Python – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| List vs Tuple | List mutable; tuple immutable |
| *args, **kwargs | Variable positional and keyword args |
| GIL | One thread executes bytecode at a time |
| Duck typing | Type by behavior, not declaration |

---

## Top 55 Interview Q&A – Python

Q1: What is the difference between list and tuple?
> "List is mutable—you can append, remove, change elements. Tuple is immutable—once created, you can't modify. Use tuple for fixed data (e.g. coordinates, dict keys), list when you need to change. Tuple is slightly more memory-efficient and can be hashed if elements are hashable."

Q2: When would you use a tuple as a dictionary key?
> "When the key needs to be immutable and hashable. For example, (user_id, date) as key for cached results. Lists can't be keys because they're mutable and unhashable."

Q3: List comprehension vs for loop—when to use which?
> "List comprehension is more Pythonic and faster for simple transforms: [x*2 for x in items]. Use a for loop when logic is complex, you need side effects, or multiple statements. Comprehensions can get hard to read if nested or long."

Q4: What is the mutable default argument trap?
> "def f(x=[]) creates one list object shared across all calls. If you append to x, every call sees the change. Fix: def f(x=None): x = x or []. Defaults are evaluated once at definition time."

Q5: How does *args work?
> "*args collects extra positional arguments into a tuple. def f(a, *args): args is (2,3) when you call f(1,2,3). Use when you don't know how many args. Can also unpack: f(*[1,2,3])."

Q6: How does **kwargs work?
> "**kwargs collects extra keyword arguments into a dict. def f(**kwargs): kwargs is {'a':1,'b':2} for f(a=1,b=2). Use for optional named params or passing through. Order: def f(a, *args, b, **kwargs)—b is keyword-only."

Q7: What is a decorator and how does it work?
> "A decorator is a function that takes another function and returns a wrapped version. @decorator def foo(): becomes foo = decorator(foo). Used for logging, auth, timing, caching. Implement with functools.wraps to preserve metadata."

Q8: How do you write a decorator that accepts arguments?
> "Return a decorator: def limit(n): return lambda f: wrapper. So @limit(5) becomes limit(5)(foo). The outer function takes args; inner takes the function. Or use a class with __call__."

Q9: Why use functools.wraps?
> "Without it, the wrapped function gets wrapper's __name__, __doc__, etc. That breaks introspection and debugging. @wraps(func) copies metadata from func to the wrapper. Always use it in decorators."

Q10: Explain __init__ vs __new__.
> "__new__ creates and returns the object; __init__ initializes it. __new__ is a class method; __init__ is instance. Use __new__ for immutable types (override to control creation) or singletons. __init__ is what you usually override."

Q11: What is the difference between classmethod and staticmethod?
> "classmethod gets cls as first arg; use for factory methods (from_string) or alternate constructors. staticmethod gets neither self nor cls; use for utilities that belong logically to the class. Both are called on the class."

Q12: What is MRO (Method Resolution Order)?
> "Python uses C3 linearization for multiple inheritance. Class.mro() shows the order. Ensures each class appears once; respects local precedence and monotonicity. super() calls the next class in MRO."

Q13: What is duck typing?
> "'If it walks like a duck and quacks like a duck, it's a duck.' We care about behavior, not type. If an object has .read(), we can use it as a file-like object. Enables polymorphism without inheritance."

Q14: Shallow copy vs deep copy?
> "Shallow: copy.copy()—top-level is new, nested objects are shared. Deep: copy.deepcopy()—recursive copy, fully independent. Use deep when you modify nested structures and don't want to affect the original."

Q15: How does Python manage memory?
> "Reference counting (primary)—each object has a count; when it hits 0, it's freed. Plus a cyclic garbage collector for reference cycles. gc.collect() forces a collection. No manual free—automatic."

Q16: What is the GIL and why does it matter?
> "Global Interpreter Lock: only one thread executes Python bytecode at a time. Simplifies CPython but limits CPU parallelism with threads. I/O-bound code releases GIL during I/O, so threads still help. For CPU-bound, use multiprocessing."

Q17: When would you use threading vs multiprocessing?
> "Threading: I/O-bound (network, disk)—GIL is released during I/O. Multiprocessing: CPU-bound—separate processes, separate interpreters, true parallelism. Threading is lighter; multiprocessing avoids GIL."

Q18: What is asyncio and when to use it?
> "Asyncio is for async I/O with coroutines. async def, await. Single-threaded, cooperative—yields during I/O. Great for many concurrent I/O operations (APIs, DB, files). Don't use for CPU-bound work."

Q19: What is a generator and how is it different from a list?
> "A generator yields values one at a time; lazy. gen = (x*2 for x in range(10)) or def gen(): yield x. Saves memory for large sequences. Iterable once. Use when you don't need all values at once."

Q20: What is the difference between iterable and iterator?
> "Iterable has __iter__ (can be looped). Iterator has __iter__ and __next__ (produces values). iter(iterable) returns iterator. For loops use iter() then next() until StopIteration."

Q21: What is a context manager and how do you write one?
> "Ensures setup and cleanup: with open('f') as f: .... Class with __enter__ and __exit__, or @contextmanager with yield. __exit__ runs even on exception. Use for files, locks, DB connections."

Q22: What does the else clause in try/except do?
> "else runs only if no exception was raised in try. Use for code that should run on success but not in except or finally. finally always runs; else runs only on success."

Q23: Why avoid bare except?
> "except: catches everything including KeyboardInterrupt and SystemExit. You can't re-raise properly. Use except Exception: for most cases, or catch specific exceptions. Bare except hides bugs."

Q24: What is the difference between == and is?
> "== checks value equality (calls __eq__). is checks identity—same object in memory. Use is for None, True, False (singletons). For other objects, is is wrong—a is b can be False even if a == b."

Q25: How do you handle multiple exceptions?
> "except (ValueError, TypeError) as e: catches either. Or separate except blocks for different handling. Or except Exception then check type. Order matters—put more specific first."

Q26: What is __slots__ and why use it?
> "__slots__ = ['a','b'] restricts instance attributes. Saves memory (no __dict__) and prevents typos. Trade-off: no dynamic attributes, inheritance quirks. Use for many instances with fixed attrs."

Q27: What is a metaclass?
> "A metaclass is the class of a class. type is the default. Metaclass creates classes; controls class creation. Advanced—used for ORMs, APIs, validation. Most code doesn't need custom metaclasses."

Q28: What is the difference between @property and a method?
> "@property makes attribute access: obj.x instead of obj.x(). Use for computed attributes or validation on get/set. Under the hood it's a descriptor. Keeps API clean."

Q29: How does the with statement work?
> "with expr as var: calls expr.__enter__(), assigns result to var, runs body, then calls expr.__exit__() even on exception. __exit__ can suppress by returning True. Ensures cleanup."

Q30: What is * unpacking in function calls?
> "f(*[1,2,3]) unpacks list to positional args: f(1,2,3). f(**{'a':1}) unpacks dict to keyword args: f(a=1). Useful for forwarding args or building calls dynamically."

Q31: What is the difference between range and xrange (Python 2) / range (Python 3)?
> "In Python 3, range is a lazy sequence—doesn't build list. Like Python 2's xrange. For i in range(10**9) is memory-efficient. Use list(range(n)) if you need a list."

Q32: What are * and ** in function definitions?
> "*args collects extra positional into tuple. **kwargs collects extra keyword into dict. def f(a, *args, b=1, **kwargs). After * you can have keyword-only params."

Q33: What is the purpose of __repr__ vs __str__?
> "__repr__ should be unambiguous; for developers. __str__ for end users. repr(obj) calls __repr__; print(obj) calls __str__ (falls back to __repr__). __repr__ often returns eval-able string."

Q34: What is a descriptor?
> "An object with __get__, __set__, __delete__. Used by property, classmethod, staticmethod. Enables computed attributes, validation. Low-level but powers many features."

Q35: How do you make a class support the with statement?
> "Implement __enter__ and __exit__. __enter__ returns the resource (or self). __exit__(self, exc_type, exc_val, exc_tb) handles cleanup; return True to suppress exception."

Q36: What is the difference between __getattr__ and __getattribute__?
> "__getattribute__ is called for every attribute access. __getattr__ only when attribute not found. Be careful with __getattribute__—can cause infinite recursion. Use __getattr__ for fallback."

Q37: What is a weak reference?
> "weakref.ref(obj) doesn't prevent garbage collection. When obj is collected, ref returns None. Use for caches, avoiding circular refs. strong refs keep objects alive."

Q38: How do you implement a singleton?
> "Override __new__: if cls not in cls._instances: cls._instances[cls] = super().__new__(cls). Or use a decorator, or a module-level variable. Consider if you really need a singleton."

Q39: What is the difference between import and from import?
> "import mod: use mod.foo. from mod import foo: use foo directly. from mod import * imports all (avoid—pollutes namespace). Import runs module code once; cached in sys.modules."

Q40: What is __main__?
> "When you run python script.py, __name__ is '__main__'. Use if __name__ == '__main__': for code that runs only when executed directly, not when imported. Enables both import and run."

Q41: What is a lambda and its limitations?
> "lambda x: x*2 is an anonymous function. Single expression only—no statements, no assignments. Use for simple one-liners (sort keys, map). For anything else, use def."

Q42: What is the purpose of pass?
> "A no-op statement. Use when syntax requires a block but you have nothing to put: def empty(): pass. Or as placeholder during development."

Q43: What is the difference between / and //?
> "/ is true division—always float in Python 3. // is floor division—integer result (truncates toward minus infinity). 7/2 is 3.5; 7//2 is 3. -7//2 is -4."

Q44: How do you swap two variables?
> "a, b = b, a. Python evaluates the right side first, then assigns. Tuple unpacking. No temp variable needed."

Q45: What is the purpose of the Ellipsis (...)?
> "Ellipsis literal. Used in type hints: Tuple[int, ...]. In NumPy for slicing. Can be used as placeholder (like pass). Minimal use in everyday code."

Q46: What is the difference between del and None?
> "del removes the name binding—variable no longer exists. x = None keeps the name but points to None. del removes from namespace; useful for cleaning up references."

Q47: How do you create an immutable class?
> "Override __setattr__ to prevent changes, or use __slots__ and don't provide setters. Or use a namedtuple or dataclass with frozen=True. Depends on level of immutability needed."

Q48: What is the purpose of __all__?
> "Defines what gets exported with from module import *. __all__ = ['foo','bar']. Without it, all public names (no leading _) are exported. Document intended public API."

Q49: How do you profile Python code?
> "cProfile: python -m cProfile script.py. Or profile in code with cProfile.run(). Analyze with pstats or snakeviz. Identifies bottlenecks. Also line_profiler for line-by-line."

Q50: What is the difference between encoding and decoding?
> "Encode: string → bytes (str.encode('utf-8')). Decode: bytes → string (b.decode('utf-8')). Default encoding is often UTF-8. Specify when reading/writing files or dealing with legacy data."

Q51: How do you handle circular imports?
> "Restructure—move shared code to a third module. Or import inside the function that needs it. Or use TYPE_CHECKING and forward refs for type hints. Circular imports indicate design issue."

Q52: What is the purpose of __file__?
> "Path to the current module's file. Use for finding paths relative to the module: os.path.join(os.path.dirname(__file__), 'data.txt'). Useful for loading resources."

Q53: What is the difference between NotImplemented and NotImplementedError?
> "NotImplemented: return from __eq__ etc. when you can't handle the comparison—Python tries the other object's method. NotImplementedError: exception to raise for abstract methods—must override."

Q54: How do you make a class iterable?
> "Add __iter__ returning an iterator (object with __next__). Or make __iter__ a generator: def __iter__(self): yield from self.items. for x in obj uses __iter__."

Q55: What is the purpose of __dict__?
> "Dict holding instance attributes. obj.__dict__ gives writable attrs. __slots__ removes __dict__ to save memory. Classes have __dict__ for class-level attributes."

---

## Key Talking Points

- List vs tuple: mutable vs immutable. Dict keys must be hashable.
- Mutable default: use None, then x = x or [].
- GIL: threads for I/O; multiprocessing for CPU.
- Use functools.wraps in decorators. Context managers for cleanup.
- Duck typing; MRO for inheritance. asyncio for I/O concurrency.
