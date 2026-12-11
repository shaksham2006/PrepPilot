import random

# Each question: (question, options, correct option)
BANK = {
    "DSA": [("Time complexity of binary search?", ["O(n)", "O(log n)", "O(n log n)"], "O(log n)"),
            ("Which structure is First In, First Out?", ["Stack", "Queue", "Tree"], "Queue"),
            ("Worst-case time of quicksort?", ["O(n log n)", "O(n)", "O(n²)"], "O(n²)")],
    "SQL": [("Which clause filters grouped rows?", ["WHERE", "HAVING", "ORDER BY"], "HAVING"),
            ("Which join keeps every row of the left table?", ["INNER", "LEFT", "CROSS"], "LEFT"),
            ("A primary key can contain NULL.", ["True", "False"], "False")],
    "Python": [("Which type is immutable?", ["list", "dict", "tuple"], "tuple"),
               ("What is len({1, 1, 2})?", ["2", "3", "1"], "2"),
               ("Which keyword creates a generator?", ["return", "yield", "pass"], "yield")],
    "Programming": [("Hiding internal data inside a class is called?", ["Encapsulation", "Recursion", "Compilation"], "Encapsulation"),
                    ("Same method name, different parameters in one class is?", ["Overriding", "Overloading", "Inheritance"], "Overloading"),
                    ("A child class reusing a parent's members is?", ["Inheritance", "Abstraction", "Casting"], "Inheritance")],
    "OS & Networks": [("Which protocol guarantees ordered delivery?", ["UDP", "TCP", "IP"], "TCP"),
                      ("What does DNS do?", ["Assigns IPs to devices", "Maps names to IP addresses", "Encrypts data"], "Maps names to IP addresses"),
                      ("Which is NOT needed for deadlock?", ["Mutual exclusion", "Preemption", "Circular wait"], "Preemption")],
    "Statistics": [("Which is most affected by outliers?", ["Median", "Mean", "Mode"], "Mean"),
                   ("Standard deviation is the square root of?", ["Variance", "Mean", "Range"], "Variance"),
                   ("Probability of two heads in two fair tosses?", ["1/2", "1/3", "1/4"], "1/4")],
    "ML Concepts": [("High training and low test accuracy means?", ["Underfitting", "Overfitting", "Good fit"], "Overfitting"),
                    ("Which is unsupervised?", ["K-Means", "Logistic Regression", "Naive Bayes"], "K-Means"),
                    ("Best metric when missing a positive is costly?", ["Recall", "Precision", "Accuracy"], "Recall")],
    "Excel": [("Which function looks up a value in a column?", ["VLOOKUP", "CONCAT", "ROUND"], "VLOOKUP"),
              ("Which tool summarises large data quickly?", ["Pivot table", "Spell check", "Freeze panes"], "Pivot table"),
              ("Which keeps a cell reference fixed when copied?", ["A1", "$A$1", "#A1"], "$A$1")],
    "Visualisation": [("Best chart for a trend over time?", ["Pie", "Line", "Radar"], "Line"),
                      ("Best chart for the relation between two numbers?", ["Scatter", "Pie", "Bar"], "Scatter"),
                      ("A bar chart's value axis should start at?", ["Zero", "The minimum", "Any value"], "Zero")],
    "Aptitude": [("20% of 250 is?", ["40", "50", "60"], "50"),
                 ("A does a job in 6 days, B in 3. Together?", ["2 days", "4.5 days", "3 days"], "2 days"),
                 ("Next: 2, 6, 12, 20, ?", ["28", "30", "32"], "30")],
}

# Skills that share a question bank. Projects and Communication have no quiz.
ALIAS = {"DBMS & SQL": "SQL", "C++ / Java / Python": "Programming", "Maths & Statistics": "Statistics"}

EXTRA = """DSA|Which structure does recursion use?|Stack|Queue|Heap
DSA|Average lookup time in a hash table?|O(1)|O(n)|O(log n)
DSA|Inorder traversal of a BST gives keys in what order?|Sorted|Random|Level by level
DSA|Which algorithm finds shortest paths in an unweighted graph?|BFS|DFS|Binary search
DSA|Which sort is stable?|Merge sort|Heap sort|Selection sort
SQL|Which removes all rows but keeps the table?|TRUNCATE|DROP|ALTER
SQL|Which counts only non-NULL values?|COUNT(column)|COUNT(*)|Both
SQL|Which removes duplicate rows from a result?|DISTINCT|UNIQUE BY|LIMIT
SQL|A foreign key usually refers to?|A key in another table|An index name|A view
SQL|Which normal form removes partial dependencies?|2NF|1NF|3NF
Python|What does [1, 2, 3][-1] return?|3|1|An error
Python|Which creates an empty set?|set()|{}|[]
Python|What is 7 // 2?|3|3.5|4
Python|Which block handles an error?|except|elif|finally only
Python|What does 'ab' * 2 give?|'abab'|'ab2'|An error
Programming|Which runs when an object is created?|Constructor|Destructor|Iterator
Programming|Redefining a parent method in a child is?|Overriding|Overloading|Encapsulation
Programming|A function that calls itself is?|Recursive|Static|Virtual
Programming|Showing only essential details is?|Abstraction|Compilation|Serialisation
Programming|Which member is shared by all objects of a class?|Static|Local|Temporary
OS & Networks|Default port for HTTPS?|443|80|25
OS & Networks|Threads of one process share?|Memory space|Their stacks|Their registers
OS & Networks|Which memory is the fastest?|Cache|RAM|SSD
OS & Networks|Which layer does IP belong to?|Network|Transport|Application
OS & Networks|Round Robin scheduling relies on?|A time quantum|Job priority only|Shortest job
Statistics|Median of 3, 9, 4?|4|9|5.3
Statistics|Correlation always lies between?|-1 and 1|0 and 1|0 and 100
Statistics|Correlation proves causation.|False|True|Only if above 0.9
Statistics|Mean of 2, 4, 6, 8?|5|4|6
Statistics|A normal distribution is?|Symmetric|Right skewed|Left skewed
ML Concepts|Data used for the final unbiased check?|Test set|Training set|Validation labels only
ML Concepts|Which predicts a continuous value?|Linear regression|K-Means|Apriori
ML Concepts|PCA is mainly used for?|Reducing dimensions|Labelling data|Removing duplicates
ML Concepts|Which reduces overfitting?|Regularisation|More parameters|Testing on training data
ML Concepts|KNN is affected by feature scale.|True|False|Only for text
Excel|Which function adds cells meeting a condition?|SUMIF|COUNTA|AVERAGE
Excel|A formula starts with?|=|#|@
Excel|Which counts non-empty cells?|COUNTA|COUNT|LEN
Excel|Which highlights cells based on a rule?|Conditional formatting|Merge cells|Wrap text
Excel|Which returns one of two values from a test?|IF|MAX|TRIM
Visualisation|Best chart to show a distribution?|Histogram|Line|Pie
Visualisation|A box plot shows the?|Median and quartiles|Only the mean|Row names
Visualisation|Pie charts work best with?|Few categories|Many categories|Time series
Visualisation|A heatmap encodes values using?|Colour|Font|Line style
Visualisation|Best chart to compare categories?|Bar|Scatter|Histogram
Aptitude|Speed for 120 km in 2 hours?|60 km/h|40 km/h|240 km/h
Aptitude|Average of 10, 20, 30?|20|15|30
Aptitude|Cost 100, sold at 125. Profit percent?|25%|20%|125%
Aptitude|If 3x + 5 = 20, then x is?|5|15|3
Aptitude|Simple interest on 1000 at 10% for 2 years?|200|100|210"""

# In EXTRA the first option is the correct one; shuffle so its position varies.
for line in EXTRA.splitlines():
    bank, question, correct, *others = line.split("|")
    options = [correct, *others]
    random.Random(question).shuffle(options)
    BANK[bank].append((question, options, correct))
