# Project 4  
##   
## Task 1:  
  
- **Runnable:** interface to define a task that a thread can execute  
- **Thread:** class that represents a unit of execution, can run a Runnable task on a separate call stack  
- **Interface:** defines method signatures only (no implementation)  
- **Class:** defines variables and methods that can be readily used  
  
7. **Observation 1: **  
  
**If Beunos Dias! is the first output in the terminal, if not run it again till it is:**  
* Capacity is 10, so loop around logic is used.  
* 10 queue entries were printed starting from index 1.  
* First output is different because Thread.sleep() was inside the while loop.  
* Producer.HW was started before Producer.BD, so HW was enqueued before BD.  
* However, the Consumer thread read BD and then slept, leaving HW unread.  
* This is the OS scheduling the BD thread to run before the HW thread.  
* Remaining outputs were HW, as the Producer.HW thread was active while others were paused at breakpoints.  
* Reading progressed until it caught up with writing, where unread count (yet to read) became 0.  
  
10. **Observation 2: **  
* BD adds 10 entries; Consumer shows outdated “0 yet to read”.  
* On resume, updates to shared copy: “9 yet to read”.  
* Terminal prints BD entries 2–11 (1 was in the last batch).  
  
15. **Observation 3: **  
* greeting is a local variable in Producer, so only HW thread uses updated greeting.  
* elements_not_yet_read shows 10, but it’s a local copy.  
* Thread needs repeated resumes until 10 updated greetings are added.  
* Same logic applies to Consumer thread.  
* Terminal prints 10 updated greetings from queue.  
* Greeting count continues from HW thread since it’s a local variable and unchanged by greeting update.  
  
18. **Observation 4: **  
* elements_not_yet_read is shared across threads.  
* Running BD once adds 1 entry at index 1, updates unread count to 9.  
* Consumer prints BD entry at 1 and 8 old entries.  
* BD count is correct; HW counts repeat as old entries were reread after manual changes.  
  
21. **Observation 5: **  
* where_to_read and where_to_write pointers are no longer aligned at checkpoint 1.  
* New entries now added at index 2; reading starts at index 0.  
* Queue loops around, so entries print in circular order.  
* Output starts with entries 21, 22 (at top), then 13–20 (middle).  
* Final output: 13 to 22 — the 10 new BD entries added and read.  
  
  
## Task 2:  
  
**join():**  
* synchronized method which stops main from merging all the threads before completion.  
* getState() results in TERMINATED state  
  
**MergeSorter.merge()**  
* Added to temp array in increasing order  
* Remaining elements are added to the temp array  
* Elements of the temp array is transferred to the original array  
* Describe what’s happening in the animation   
  
*Explanation of what is happening during the code in the finally block. Must include reference to what the previous threads had done and why your code is working.*  
  
*3 unnecessary details you can mention: the comparator is passed into the threads, the merge methods are in place so no new array is created, and the set values function is responsible for the repaint which is bad design*  
  
![Running](Attachments/Lifecycle-and-States-of-a-Thread-in-Java-1.png)  
