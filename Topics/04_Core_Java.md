# Core Java – Interview Guide (50+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Encapsulation | Hide data; expose via methods |
| Inheritance | Subclass extends superclass; reuse code |
| Polymorphism | Same interface; different behavior (override, overload) |
| Abstraction | Hide implementation; show interface (abstract class, interface) |
| HashMap | Hash; O(1) get/put; buckets; collision →链表 or tree (Java 8+) |
| ArrayList vs LinkedList | Array-based O(1) get vs linked O(1) insert/remove ends |
| String | Immutable; string pool; intern() |
| Checked vs Unchecked | Must handle vs RuntimeException (optional) |
| synchronized vs volatile | Mutual exclusion + visibility vs visibility only |
| JVM vs JRE vs JDK | Run bytecode vs run+libs vs dev kit |

---

## Top 55 Interview Q&A – Core Java

Q1: What are the four pillars of OOP?
> "Encapsulation, inheritance, polymorphism, and abstraction. Encapsulation hides data and exposes it through methods. Inheritance lets a subclass reuse and extend superclass behavior. Polymorphism allows the same interface to behave differently—compile-time via overloading, runtime via overriding. Abstraction hides implementation details behind interfaces or abstract classes."

Q2: What is encapsulation and why is it important?
> "Encapsulation means bundling data with the methods that operate on it, and restricting direct access to internal state. Fields are typically private; access is through public getters/setters. Benefits: validation in setters, change internal representation without breaking clients, and control who can modify what. It's the foundation of maintainable, secure code."

Q3: Explain inheritance. What is the diamond problem?
> "Inheritance allows a subclass to inherit fields and methods from a superclass using 'extends'. The diamond problem occurs with multiple inheritance: if B and C extend A, and D extends both B and C, which A's version does D get? Java avoids this by allowing only single inheritance for classes. Interfaces can have multiple inheritance because they don't carry state."

Q4: What is polymorphism? Compile-time vs runtime?
> "Polymorphism means one interface, many behaviors. Compile-time polymorphism: method overloading—same name, different parameters; resolved at compile time. Runtime polymorphism: method overriding—subclass overrides superclass method; resolved at runtime based on the actual object type. The reference type decides what's callable; the object type decides which implementation runs."

Q5: What is abstraction? Interface vs abstract class?
> "Abstraction hides implementation and exposes only what's needed. Interface: pure contract, no implementation (before Java 8); can have multiple per class. Abstract class: can have partial implementation, constructors, and fields; single inheritance. Use interface for 'can-do' behavior; abstract class when you need shared base logic."

Q6: Why can't interfaces have instance fields before Java 8?
> "Interfaces define a contract, not state. Allowing instance fields would introduce state into a construct meant for behavior-only. Java 8 added static and default methods for shared logic, but still no instance fields. Abstract classes are for when you need shared state."

Q7: What are default and static methods in interfaces (Java 8)?
> "Default methods provide a default implementation that implementing classes can use or override. They allow adding methods to interfaces without breaking existing implementors. Static methods belong to the interface itself—useful for utility methods. Both enable interface evolution without forcing every implementor to change."

Q8: What is the difference between == and equals()?
> "== compares references for objects—are they the same object in memory? equals() compares logical equality—override it for content-based comparison. For Strings, equals() compares characters. Always override hashCode() when you override equals() to satisfy the contract: if equals returns true, hashCode must be equal."

Q9: Why is String immutable in Java?
> "Immutability makes Strings safe to share across threads and as keys in HashMaps. The hash can be cached since it never changes. Substring and concatenation don't modify the original. Security: strings often hold sensitive data; immutability prevents tampering. Java uses a string pool; literals can be shared safely."

Q10: What is the String pool and intern()?
> "The JVM maintains a pool of unique String literals. When you create a literal like \"hello\", the JVM checks the pool first. intern() puts a string into the pool and returns the pooled reference. Saves memory when you have many equal strings. Be careful: intern() can lead to more permanent generation usage if overused."

Q11: When to use StringBuilder vs String concatenation?
> "Use StringBuilder when you're doing many concatenations in a loop or building a string incrementally. String concatenation with + creates new objects each time—O(n²) for n appends. StringBuilder is mutable and amortized O(1) per append. For a few concatenations, + is fine and readable."

Q12: ArrayList vs LinkedList—when to use which?
> "ArrayList is backed by an array: O(1) random access, O(1) append at end, but O(n) insert/delete in the middle. LinkedList is doubly linked: O(1) insert/delete at head/tail, O(n) random access. Use ArrayList for most cases—better cache locality and lower overhead. Use LinkedList when you frequently add/remove at ends and rarely index by position."

Q13: HashSet vs TreeSet vs LinkedHashSet?
> "HashSet: hash-based, O(1) add/contains, unordered. TreeSet: red-black tree, sorted order, O(log n). LinkedHashSet: maintains insertion order, O(1) add/contains. Use HashSet for fast lookup with no order; TreeSet when you need sorting; LinkedHashSet when insertion order matters."

Q14: How does HashMap work internally?
> "HashMap uses an array of buckets. Key's hashCode determines the bucket; collisions are resolved by chaining (linked list) or, in Java 8+, by converting to a tree when the list exceeds a threshold. get/put are O(1) average. null key is allowed (goes to bucket 0). Capacity and load factor affect resize behavior."

Q15: What is the hashCode and equals contract?
> "If two objects are equal per equals(), they must have the same hashCode. If they have the same hashCode, they may or may not be equal. hashCode should be consistent—same object must return same value. Violating this breaks HashSet and HashMap—objects might not be found or might duplicate."

Q16: HashMap vs HashTable vs ConcurrentHashMap?
> "HashMap: not thread-safe, allows one null key and null values. HashTable: thread-safe via synchronized methods, no nulls, slower. ConcurrentHashMap: thread-safe with fine-grained locking, better concurrency, no null keys or values. Use ConcurrentHashMap for concurrent access; avoid HashTable in new code."

Q17: What is the difference between Comparable and Comparator?
> "Comparable is implemented by the class itself—defines natural order via compareTo. Comparator is external—a separate class or lambda that compares two objects. Use Comparable for a single natural order; Comparator when you need multiple ordering strategies or can't modify the class."

Q18: What are checked vs unchecked exceptions?
> "Checked exceptions extend Exception (not RuntimeException)—compiler forces you to handle them with try-catch or throws. Unchecked extend RuntimeException—no compile-time requirement. Checked are for recoverable conditions (IOException); unchecked for programming errors (NullPointerException). Design choice: use checked when caller should handle; unchecked for bugs."

Q19: What is the purpose of finally?
> "finally runs after try and catch, whether or not an exception occurred. Use it for cleanup—closing files, releasing locks. It runs even when you return from try or throw from catch, except for System.exit() or JVM crash. With try-with-resources, you often don't need explicit finally for close."

Q20: What is try-with-resources?
> "Automatically closes resources that implement AutoCloseable. You declare resources in parentheses after try; they're closed in reverse order when the block exits (normally or via exception). Replaces manual finally blocks and handles suppressed exceptions. Essential for streams, connections, and readers."

Q21: What is the difference between final, finally, and finalize?
> "final: variable can't be reassigned; method can't be overridden; class can't be extended. finally: block that always runs after try-catch. finalize(): deprecated method called by GC before collection—unreliable timing, don't use; prefer try-with-resources or Cleaner."

Q22: How do you create a thread in Java?
> "Extend Thread and override run(), or implement Runnable and pass to a Thread. Prefer Runnable—separates task from runner, allows composition. For modern code, use ExecutorService and submit tasks rather than creating threads directly. Call start(), not run()—run() executes in the current thread."

Q23: What is the difference between Runnable and Callable?
> "Runnable has run() returning void; Callable has call() returning a value and can throw checked exceptions. ExecutorService.submit(Callable) returns a Future for the result. Use Callable when you need a return value or exception propagation from the task."

Q24: What does synchronized do?
> "Provides mutual exclusion—only one thread can execute a synchronized block or method on the same object at a time. Also guarantees visibility: changes made by one thread are visible to the next thread that acquires the lock. Use on methods or synchronized(obj) blocks. Can cause contention and deadlock if used carelessly."

Q25: synchronized vs volatile—when to use which?
> "synchronized provides mutual exclusion and visibility; volatile provides visibility only. Use volatile for a single variable that's written by one thread and read by others—e.g. a stop flag. Use synchronized when you need atomic read-modify-write or multiple related updates. volatile is lighter but more limited."

Q26: What is a deadlock and how do you avoid it?
> "Deadlock: two or more threads wait for each other's locks, none can proceed. Avoid by: lock ordering—always acquire locks in the same order; tryLock with timeout; avoid nested locks when possible; use higher-level constructs like ConcurrentHashMap. Detect deadlocks via thread dumps and monitor in production."

Q27: What is ExecutorService and why use it?
> "Manages a pool of threads and a queue of tasks. Instead of creating threads manually, you submit Runnable or Callable. Benefits: reuse threads, limit concurrency, centralize tuning. Executors.newFixedThreadPool(n) for bounded parallelism; newCachedThreadPool for short-lived tasks. Shut down with shutdown() and awaitTermination()."

Q28: What is the difference between Executor and ExecutorService?
> "Executor has execute(Runnable) only. ExecutorService extends it with submit (returns Future), invokeAll, invokeAny, shutdown, etc. Use ExecutorService when you need lifecycle management, futures, or batch execution. Executor is the minimal interface."

Q29: What is the Java Memory Model (JMM)?
> "Defines how threads interact through memory. Changes by one thread may not be immediately visible to others due to caching. volatile and synchronized establish happens-before relationships, ensuring visibility. Without proper synchronization, you can see stale data or reordered operations—hence the need for volatile/synchronized."

Q30: What is the difference between JVM, JRE, and JDK?
> "JVM runs bytecode; it's the runtime. JRE is JVM plus core libraries—what you need to run Java apps. JDK is JRE plus compiler (javac) and development tools. To develop, you need JDK; to run only, JRE (or JVM as part of JRE) is enough. Modern JDKs often bundle JRE."

Q31: What is the classloader hierarchy?
> "Bootstrap (loads core JDK classes), Platform/Extension (loads extensions), Application (loads your classes). Parent delegation: a classloader delegates to parent before loading itself. Prevents loading multiple versions of core classes. Custom classloaders can override findClass for special loading (e.g. from network)."

Q32: How does garbage collection work?
> "GC reclaims objects that are no longer reachable. Generational: young (Eden, Survivor) and old generation. Most objects die young; young gen is collected frequently (minor GC). Objects surviving multiple collections are promoted to old gen; old gen is collected less often (major/full GC). Algorithms: G1, ZGC, Shenandoah for low-latency."

Q33: What are strong, soft, weak, and phantom references?
> "Strong: normal reference; object can't be collected. Soft: collected when memory is low; good for caches. Weak: collected when no strong refs; used in WeakHashMap. Phantom: for cleanup scheduling; object already finalized. ReferenceQueue used with weak/phantom to get notified when objects are collected."

Q34: What is the difference between shallow and deep copy?
> "Shallow copy: copies the object and its field references; nested objects are shared. Deep copy: recursively copies all nested objects. Clone() by default is shallow. For deep copy, implement Cloneable and clone each field, or use serialization/deserialization, or a copy constructor."

Q35: What are Java streams and when to use them?
> "Streams provide a declarative way to process collections—map, filter, reduce, etc. They're lazy: operations run when a terminal op is called. Use for readable, chainable data processing. Be aware: streams are one-shot; no reuse. Prefer for read-only transformations; sometimes a loop is clearer for complex logic."

Q36: What is the difference between map and flatMap?
> "map transforms each element to one element. flatMap transforms each element to a stream and flattens the result. Use flatMap when one input maps to multiple outputs—e.g. splitting a string into words: flatMap(s -> Arrays.stream(s.split(\" \")))  ."

Q37: What are Optional and why use them?
> "Optional wraps a value that might be absent. Avoids null and makes the absence explicit. Use Optional.of for non-null, ofNullable for possibly null. Prefer orElse, orElseGet, map over get(). Don't use Optional for fields or parameters routinely; it's best for return types."

Q38: What is the difference between @Override and @FunctionalInterface?
> "@Override ensures you're actually overriding a superclass method; compile error if not. @FunctionalInterface marks an interface with exactly one abstract method for use as a lambda target; compile error if violated. Both are optional but improve safety and documentation."

Q39: What are lambdas and method references?
> "Lambdas are anonymous functions—(x, y) -> x + y. They implement functional interfaces. Method references shorthand: String::length, this::process. Used with streams, ExecutorService, and any API accepting functional interfaces. Enable concise, readable code."

Q40: What is the difference between List, Set, and Map?
> "List: ordered, allows duplicates, indexed access. Set: no duplicates, unordered (or sorted) depending on implementation. Map: key-value pairs, keys unique. List for sequences; Set for uniqueness; Map for lookups by key."

Q41: What is the fail-fast vs fail-safe iterator?
> "Fail-fast: throws ConcurrentModificationException if the collection is modified during iteration (except via iterator.remove()). HashMap, ArrayList iterators are fail-fast. Fail-safe: works on a copy or weak consistency; e.g. ConcurrentHashMap iterator. Use ConcurrentHashMap for concurrent modification and iteration."

Q42: How do you make a class immutable?
> "Make fields private and final. No setters. Don't expose mutable fields directly—return copies. Ensure no methods can modify state. If the class is extended, make it final or ensure subclasses can't break immutability. Good for thread safety and predictable behavior."

Q43: What is the difference between & and &&?
> "& is bitwise AND for integers; for booleans it's logical AND but always evaluates both operands. && is short-circuit logical AND—stops if the first is false. Use && for conditions to avoid unnecessary evaluation and potential NPE: if (x != null && x.isEmpty())."

Q44: What is autoboxing and unboxing?
> "Autoboxing: primitive to wrapper (int to Integer) automatically. Unboxing: wrapper to primitive. Convenient but can cause NPE: Integer n = null; int i = n; throws NPE. Can add overhead in loops—prefer primitives in performance-critical code. Watch for == on wrappers—compares references, not values."

Q45: What is the difference between overloading and overriding?
> "Overloading: same method name, different parameters; compile-time polymorphism; same class or inherited. Overriding: subclass replaces superclass method with same signature; runtime polymorphism. @Override helps catch mistakes. Overriding follows Liskov substitution—subclass must be substitutable for superclass."

Q46: What is the Liskov Substitution Principle?
> "Subtypes must be substitutable for their base types. If S extends T, any code expecting T should work with S. Don't override methods to do something semantically different—e.g. a Square extending Rectangle shouldn't allow independent width/height. Violations break polymorphism and lead to bugs."

Q47: What is dependency injection?
> "Objects receive their dependencies from outside rather than creating them. Enables loose coupling and testability—you can inject mocks. Can be done via constructors, setters, or a framework like Spring. Constructor injection is preferred: dependencies explicit and immutable."

Q48: What is the difference between throw and throws?
> "throw is a statement that throws an exception: throw new IOException(). throws is a method declaration: void read() throws IOException—declares that the method may throw that exception. Callers must handle or declare. Use throw to signal errors; throws to document them."

Q49: What is a static block and when is it executed?
> "static { ... } runs when the class is loaded, once per class. Use for static initialization—loading native libs, building static caches. Runs before any static method or field access. Instance initializer blocks run per object creation, before the constructor."

Q50: What is the difference between identity and equality?
> "Identity: same object in memory—== for objects. Equality: logically equivalent—equals(). Two objects can be equal but not identical. For primitive wrappers, prefer equals(); == can fail due to caching. For your classes, override equals() and hashCode() for logical equality."

Q51: How does Java handle multiple inheritance?
> "Classes can extend only one class—no multiple inheritance of state. Interfaces can extend multiple interfaces. A class can implement multiple interfaces. Default methods in interfaces provide behavior; if there's a conflict, the class must override. This avoids the diamond problem while allowing composition of behaviors."

Q52: What is the module system (Java 9)?
> "Modules group packages and control visibility. module-info.java declares the module name, requires (dependencies), and exports (public API). Enables strong encapsulation—internal packages can be hidden. Helps with startup (jlink for smaller runtime) and clarity of dependencies."

Q53: What are records (Java 16)?
> "Records are compact way to define immutable data carriers. record Point(int x, int y) {}—generates constructor, getters, equals, hashCode, toString from the components. Final class, final fields. Use for DTOs, value objects. Can add compact constructor for validation."

Q54: What are sealed classes (Java 17)?
> "Sealed classes restrict which classes can extend or implement them. permit clause lists allowed subclasses. Enables exhaustive switch—compiler knows all possibilities. Improves modeling of constrained hierarchies and makes pattern matching safer."

Q55: How do you design for thread safety?
> "Prefer immutability—no shared mutable state. Use thread-safe collections (ConcurrentHashMap, CopyOnWriteArrayList). Confine mutable state to one thread. Use synchronization only when necessary; consider atomic classes (AtomicInteger) for simple cases. Document thread-safety guarantees. Test under load."

---

## Key Talking Points

- OOP: encapsulation, inheritance, polymorphism, abstraction.
- String immutable; == vs equals; StringBuilder for many appends.
- Collections: ArrayList vs LinkedList; HashMap internals; ConcurrentHashMap for concurrency.
- Exceptions: checked vs unchecked; try-with-resources.
- Concurrency: synchronized vs volatile; ExecutorService; deadlock prevention.
- JVM: classloader, GC, heap structure.
