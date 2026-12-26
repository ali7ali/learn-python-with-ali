# Syllabus

75 lessons in 9 parts.

## Part 1: First steps (lessons 01–07)

Install Python, write small programs, and read error messages without fear.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 01 | What Python is, and why AI uses it | Install Python with uv, and an editor. Run a first program from a file and in the interactive prompt. See how Python calls fast C and GPU code. | Models are described in Python and calculated in fast compiled code. |
| 02 | The terminal and your project folder | Move through folders in the terminal. Run Python files and stop a program. Know what a path is on Windows, Mac and Linux. | Cloud GPUs are often used only through a terminal. |
| 03 | Values, variables and types | Use int, float, str, bool and None. Understand that a name points to an object. Check a type and convert between types. | Settings of a model, such as its learning rate and batch size, are plain variables. |
| 04 | Numbers and precision | Use all arithmetic operators, with their order. Explain why 0.1 + 0.2 is not exactly 0.3. Compare floats safely with math.isclose. | Rounding errors and 16-bit floats matter in training. |
| 05 | Text and f-strings | Index and slice a string. Use the main string methods. Format numbers and text with f-strings. | Prompts and training data are strings. |
| 06 | Input, output and errors | Read input and convert it. Read a traceback from the bottom up. Tell syntax, runtime and logic errors apart. | Reading long tracebacks is a daily task with AI libraries. |
| 07 | Decisions | Compare values and combine conditions. Write if, elif and else. Use truthiness, and match for clear cases. | Stop training when the result no longer improves. |

## Part 2: Loops and problem solving (lessons 08–12)

Repeat work, find mistakes step by step, and solve a problem with an algorithm.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 08 | for loops and range | Loop over text and ranges. Collect a result step by step. Use enumerate and zip. | An epoch is one loop over the training data. |
| 09 | while, break and continue | Repeat until a condition changes. Leave or skip a step. Avoid endless loops. | A chatbot writes one token after another until a stop token. |
| 10 | Debugging like an engineer | Trace a program by hand. Use breakpoints and the VS Code debugger. Make a small example that shows the bug. | Most time in AI code goes into finding silent mistakes. |
| 11 | Algorithms that search for an answer | Guess and check. Bisection search. Newton's method for square roots. | Training also moves step by step to a better answer. |
| 12 | Project 1: the computer guesses your number | Plan a program before writing it. Use bisection in a real game. Test the edge cases by hand. | The first complete program, from idea to result. |

## Part 3: Data structures (lessons 13–19)

Choose the right container, and know when two names share the same data.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 13 | Lists | Create, slice, change and sort lists. Tell apart methods that change a list and those that return a new one. Use nested lists as a table. | A list of numbers is a vector, a nested list is a matrix. |
| 14 | Mutability, aliasing and copies | See when two names share one object. Tell == from is. Make shallow and deep copies. | NumPy views and PyTorch tensors share memory in a similar way. |
| 15 | Tuples and unpacking | Use fixed records. Unpack values, also with a star. Return and swap several values. | The shape of a tensor behaves like a tuple. |
| 16 | Dictionaries | Store and look up by key. Handle missing keys. Loop, update and nest dictionaries. | A vocabulary maps every token to a number. |
| 17 | Sets, Counter and defaultdict | Remove duplicates and compare groups. Count with Counter. Group with defaultdict. | Token counts and duplicate removal in datasets. |
| 18 | Comprehensions | Build lists, dictionaries and sets in one line. Filter while building. Know when a normal loop is clearer. | Common in tokenizers and data preparation. |
| 19 | Project 2: a text generator that only counts | Count which letter follows which. Turn counts into probabilities. Generate new names. | The first taste of AI lesson 47, n-gram models. |

## Part 4: Functions in depth (lessons 20–26)

Split a problem into small functions, and understand the advanced forms used in AI code.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 20 | Functions | Define, call and return. Write a clear docstring. Split a problem into parts. | Every layer of a network is a function. |
| 21 | Arguments | Use default and keyword arguments. Accept many values with *args and **kwargs. Avoid the mutable default mistake. | AI libraries use many keyword arguments. |
| 22 | Scope and closures | Know where Python looks for a name. Return a function that remembers a value. Avoid global variables. | Learning rate schedules are often closures. |
| 23 | Functions as values | Pass a function to a function. Use lambda and key=. Use map, filter and partial when they help. | Loss and activation functions are passed as values. |
| 24 | Recursion and trees | Write a base case and a recursive case. Follow the call stack. Walk through a tree. | Nested model parts and calculation graphs. |
| 25 | Iterators and generators | Know what a for loop does inside. Write a generator with yield. Handle data larger than memory. | Training text is streamed, not loaded at once. |
| 26 | Decorators and context managers | Read and write a decorator. Use with, and write a context manager. Measure the time of a function. | torch.no_grad works both ways. |

## Part 5: Programs you can trust (lessons 27–39)

Work with real files, tests, Git and tools, the way teams do.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 27 | Modules and the standard library | Split code into modules and packages. Use the __main__ check. Use datetime, random and other built-in modules. | Research code is organized as packages. |
| 28 | Environments and dependencies with uv | Create an isolated project. Read pyproject.toml and a lock file. Know pip and conda when you meet them. | Another person can only repeat a result with the same versions. |
| 29 | Files and folders | Read and write files with with. Build paths with pathlib. Process a large file line by line. | Datasets and saved models are files. |
| 30 | Unicode and bytes | Tell characters from bytes. Encode and decode UTF-8, also Arabic and emoji. Fix the usual encoding errors. | Many tokenizers start from bytes. |
| 31 | JSON, JSON Lines and CSV | Read and write each format. Choose the right format. Check data before using it. | Training examples are often stored as JSON Lines. |
| 32 | Regular expressions | Search and replace with patterns. Use groups. Know when a string method is enough. | Text cleaning, and the first step of many tokenizers. |
| 33 | Exceptions | Catch the right error only. Raise clear errors. Clean up with finally. | A long run should not die because of one bad record. |
| 34 | Testing with pytest | Write and run tests. Test edge cases and errors. Compare floats with a tolerance. | A test for tensor shapes finds bugs before a costly run. |
| 35 | Type hints and clean code | Read and write type hints. Check them with a type checker. Format and lint with Ruff. | Modern AI libraries are full of type hints. |
| 36 | Git and GitHub | Commit, branch and merge. Push to GitHub and open a pull request. Keep data and secrets out of a repository. | Open models and research code are shared this way. |
| 37 | Command-line programs and logging | Accept options with argparse. Write logs instead of prints. Keep settings in a config file. | Training is started from the command line with options. |
| 38 | Working with an AI coding assistant | Give a clear task with a test. Check code you did not write. Know what to keep doing yourself while learning. | Use the tool without losing the skill. |
| 39 | Project 3: build a clean text dataset | Clean and split raw text into a dataset. Remove duplicates and report statistics. Ship it as a tested command-line tool. | The data step that comes before every language model. |

## Part 6: Object-oriented Python (lessons 40–45)

Read and design classes, because every PyTorch model is one.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 40 | Classes and objects | Create a class with data and methods. Understand self. Tell class attributes from instance attributes. | A model is an object that holds its weights. |
| 41 | Special methods | Give objects a clear repr. Support +, len() and indexing. Make an object callable. | model(x) works because of __call__. |
| 42 | Properties and attribute access | Control access with property. Know how Python finds an attribute. Hook into it with __getattr__ and __setattr__. | This is how nn.Module notices the parameters you add. |
| 43 | Inheritance and composition | Extend a class with super(). Set rules with an abstract base class. Choose between inheritance and composition. | Every PyTorch model inherits from nn.Module. |
| 44 | Dataclasses, enums and protocols | Write short data classes. Use enums for fixed choices. Describe behavior with a protocol. | Model configurations are often dataclasses. |
| 45 | Project 4: build your own mini NumPy | Write an Array class with a shape. Support +, @ and indexing with clear errors. Test it against the rules of matrix math. | You will know what NumPy does before you use it. |

## Part 7: Efficient Python (lessons 46–53)

Predict which code will be slow, measure it, and fix the right part.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 46 | Big O: how code grows | Count steps. Tell O(1), O(log n), O(n) and O(n²) apart. Know the cost of list and dictionary operations. | Standard attention grows with the square of the text length. |
| 47 | Searching and sorting | Write binary search and merge sort. Compare their growth. Use sorted and bisect in real code. | Choosing the top k next tokens. |
| 48 | Hashing and memoization | Know how a dictionary finds a key. Save repeated results with lru_cache. Solve a first dynamic programming problem. | Tokenizer caches, and the idea behind the KV cache. |
| 49 | Stacks, queues, heaps and graphs | Use deque and heapq. Visit a graph with BFS and DFS. Order steps that depend on each other. | Autograd walks a graph in this order. |
| 50 | How Python runs your code | Look at bytecode. Know how reference counting frees memory. See why loops are slow and compiled code is fast. | Explains why AI code moves the heavy work to C and the GPU. |
| 51 | Measuring speed and memory | Time code correctly. Find the slow line with a profiler. Measure memory use. | Often the data loading is slow, not the model. |
| 52 | Threads and processes | Tell waiting work from calculating work. Use concurrent.futures. Know what the GIL is, and what free-threaded Python changes. | Data loaders prepare batches in parallel. |
| 53 | Async programs | Use async and await. Run many waiting tasks together. Build a queue with a worker. | An inference server handles many users this way. |

## Part 8: Scientific Python and data (lessons 54–67)

Work with arrays, tables and charts, the daily tools of an AI student.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 54 | Notebooks: Jupyter and Colab | Work in cells. Avoid the hidden order problem. Use a free GPU in Colab. | Many AI tutorials and papers come with a notebook. |
| 55 | NumPy arrays | Create arrays, and read shape and dtype. Replace loops with array operations. Measure the speed difference. | Tensors work almost the same way. |
| 56 | Indexing, views and copies | Select with slices, masks and index lists. Know when you get a view or a copy. Reshape and transpose. | A batch is cut out of the data this way. |
| 57 | Broadcasting | Apply the shape rules by hand. Add a dimension where needed. Find silent shape bugs. | One of the most common sources of wrong results in AI code. |
| 58 | Axis, sums and statistics | Reduce along the right axis. Use keepdims. Standardize columns. | Softmax and normalization layers need the right axis. |
| 59 | Random numbers and simulation | Use a seeded generator. Draw from common distributions. Estimate a probability by simulation. | Starting weights, shuffling and sampling the next token. |
| 60 | Matrix products and einsum | Use @ and check the shapes. Multiply batches of matrices. Read einsum and einops notation. | Attention is mostly matrix products. |
| 61 | Inside an array: memory and strides | Know how an array lies in memory. Explain why some loops over an array are faster. Open data larger than memory with memmap. | GPU kernels and training data files depend on memory layout. |
| 62 | Charts with Matplotlib | Draw line, scatter, bar and histogram charts. Label them so others understand. Avoid charts that mislead. | Loss curves show if training works. |
| 63 | pandas: tables | Load, select and filter. Create columns and change values safely. Handle text and missing values in pandas 3. | Look at your data before you train on it. |
| 64 | pandas: group, join and reshape | Summarize with groupby. Join two tables. Reshape, and meet Polars. | Compare model results over many runs. |
| 65 | SQL for Python users | Select, filter, group and join. Use sqlite3 from Python. Pass values safely. | Company data usually lives in a database. |
| 66 | Data from the web | Call an HTTP API. Handle errors, limits and retries. Keep API keys secret, and respect licences. | The same steps are used to call a hosted AI model. |
| 67 | Project 5: explore a real dataset | Ask a question and clean the data. Answer it with tables and charts. Write a notebook that others can run again. | The penguin data here comes back in the AI course. |

## Part 9: Ready to build AI (lessons 68–75)

Turn formulas into code, read real AI code, and publish a complete Python tool.

| No. | Lesson | What you will learn | Where AI uses it |
| --- | --- | --- | --- |
| 68 | From a formula to code | Read sums, products and indexes in a formula. Write it as a loop, then with NumPy. Check both versions against each other. | Every AI lesson moves from math to code this way. |
| 69 | A first look at PyTorch tensors | Move from NumPy to tensors. Choose dtype and device. Fix common shape and device errors. | PyTorch is opened from the inside in AI lesson 38. |
| 70 | Experiments you can repeat | Fix the random seed. Save the settings with every result. Compare runs in one table. | A result that nobody can repeat does not count. |
| 71 | A small web service | Build an API with FastAPI. Check incoming data with types. Test the service. | The base for the inference server in AI Project 5. |
| 72 | Packaging and automatic checks | Build an installable package. Run the tests on GitHub after every push. Give a release a version number. | All five AI projects end with a published release. |
| 73 | Reading real AI code | Find the entry point, the config and the model. Write the shape next to each line. Run and change one small thing. | The skill that opens every open-source model. |
| 74 | Final project 1: an experiment tracker | Design a tool with classes, SQLite and a command line. Record the settings and results of each run. Test every part. | You can use it to log your training runs in the AI course. |
| 75 | Final project 2: charts, web page, release | Show runs in charts and a small web page. Package it and write the documentation. Publish version 1.0 on GitHub. | Next stop: Learn AI with Ali, Build AI from Scratch. |
