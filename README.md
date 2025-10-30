# Dynamic AWS CPU Stress Testing System
This is a **Python/Flask-based CPU stress testing system** designed to simulate **high CPU load** scenarios, demonstrating **dynamic AWS infrastructure** deployment and scalability. The system provides APIs to control seed values, trigger CPU-intensive tasks, and can be used for Auto Scaling and load balancing testing.

## AWS Deployment & Auto Scaling
1. Configured **Security Groups** and **Load Balancer** to balance server load.
2. Defined **EC2 Launch Template** for **Auto Scaling**, providing templates for new instances.
3. Implemented automatic scaling: detects high traffic and scales **EC2 instances** dynamically to ensure stable service.
4. Leveraged **Load Balancer** to evenly distribute traffic across **EC2 instances**.

## Technical Highlights
- **Dynamic AWS Infrastructure:** Deployable on **AWS EC2**, fully compatible with **Auto Scaling** and **Elastic Load Balancer (ELB)**.
- **Flask API:** Simple RESTful API for seed management and triggering stress tests.
- **CPU Stress Testing:** Uses multiprocessing to dynamically utilize all CPU cores for load simulation.
- **Scalability:** Supports multi-instance setups for testing dynamic load balancing and scaling strategies.

## System Architecture
```
           +----------------------+
           |   AWS Load Balancer  |
           +---------+------------+
                     |
       +-------------+-------------+
       |                           |
+------+-------+           +-------+------+
| EC2 Instance |           | EC2 Instance |
|  Flask API   |           |  Flask API   |
|  (serve.py)  |           |  (serve.py)  |
+------+-------+           +-------+------+
       |                           |
       +-------------+-------------+
                     |
              stress_cpu.py
         (multiprocessing workload)
```
- **serve.py:** Provides IP query and triggers CPU stress testing API.
- **load_balancing.py:** Manages seed value to simulate variable workload parameters.
- **stress_cpu.py:** CPU-intensive tasks using multiple processes.

## Installation
1. **Clone** the repository from https://github.com/NICKLIN13/Dynamic-AWS-Infrastructure.git
2. **Navigate** into the project directory and **Run** the following commands: 
    ```py
    # Recommended: use a virtual environment
    python3 -m venv .venv
    source .venv/bin/activate

    # Install dependencies
    pip install -r requirements.txt

    # Run the API
    python serve.py
    # or
    python load_balancing.py
    ```

## API Usage
1. **Get IP Address**
    ```http
    GET /
    Response: <EC2 IP>
    ```
2. **Trigger CPU Stress Test**
    ```http
    POST /
    Response: "subprocess started!"
    ```
3. **Manage Seed Value**
    ```http
    GET / (load_balancing.py)
    Response: current seed

    POST / (load_balancing.py)
    Payload: {"num": 42}
    Response: updated seed
    ```

## Testing & Results
On an **AWS EC2 instance**, the multiprocessing CPU stress test fully utilizes all CPU cores.
Works with **ELB** and **Auto Scaling** to dynamically adjust instance count under high load.
Simulates heavy request and computation load, verifying system scalability and stability.