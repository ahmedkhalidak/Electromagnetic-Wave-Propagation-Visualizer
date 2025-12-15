تمام 👌
دي **README كاملة وجاهزة لجيت هاب** بصياغة احترافية،
وفيها **المعادلات مكتوبة بـ LaTeX** (هتظهر صح على GitHub)،
وكمان **requirements + pip install**.

تقدر تنسخها **كما هي** وتحطها في ملف `README.md`.

---

# 📡 Electromagnetic Wave Propagation Visualizer

An interactive **Python GUI application** that visualizes **electromagnetic (EM) waves**, calculates their **wavelength**, classifies them into **frequency bands**, and demonstrates different **wave propagation modes** using graphical plots.

---

## 📘 Project Overview

Electromagnetic waves span a wide frequency spectrum, from **low-frequency radio waves** used in wireless communication to **high-frequency gamma rays**.
This project helps students and engineers understand:

* The relationship between **frequency**, **wavelength**, and **energy**
* How EM waves are classified into **frequency bands**
* Different **propagation modes** (Ground Wave, Sky Wave, Line-of-Sight)
* Real-world **communication applications**

The project combines **theoretical concepts** with **visual representation**.

---

## 🎯 Features

* GUI built using **Tkinter**
* Accepts frequency input in **Hz, kHz, MHz, GHz**
* Automatically:

  * Converts frequency to Hz
  * Calculates wavelength
  * Identifies EM wave band
  * Displays propagation mode
* Interactive plots:

  * Frequency vs Wavelength (Log–Log scale)
  * Electromagnetic spectrum bands
* Educational and beginner-friendly

---

## ⚡ Electromagnetic Wave Basics

An **Electromagnetic Wave** is a wave composed of **oscillating electric and magnetic fields** that:

* Carry **energy and information**
* Do **not require a physical medium**
* Propagate through space at the **speed of light**

### Key Properties:

* Electric field ⟂ Magnetic field
* Both fields ⟂ direction of propagation
* Self-propagating due to changing fields

---

## 📐 Mathematical Relationships

### 1️⃣ Speed, Frequency, and Wavelength

[
c = f \lambda
]

Where:

* ( c ) = Speed of light ( \approx 3 \times 10^8 , \text{m/s} )
* ( f ) = Frequency (Hz)
* ( \lambda ) = Wavelength (m)

[
\lambda = \frac{c}{f}
]

---

### 2️⃣ Energy of an Electromagnetic Wave

[
E = h f
]

Where:

* ( E ) = Energy of a photon (Joules)
* ( h ) = Planck’s constant
  [
  h = 6.626 \times 10^{-34} , \text{J·s}
  ]

By substituting ( f = \frac{c}{\lambda} ):

[
E = \frac{h c}{\lambda}
]

🔹 **Higher frequency ⇒ Higher energy**
🔹 **Shorter wavelength ⇒ Higher energy**

---

## 🌍 Electromagnetic Wave Propagation Modes

### 🔸 Ground Wave Propagation

* Travels along the Earth’s surface
* Works best at **low & medium frequencies**
* Follows Earth’s curvature
* Used in:

  * AM radio
  * Maritime communication

---

### 🔸 Sky Wave Propagation

* Waves are transmitted upward and **reflected by the ionosphere**
* Enables long-distance communication
* Best for **HF band (3–30 MHz)**
* Used in:

  * Shortwave radio
  * International broadcasting
  * Military communication

---

### 🔸 Line-of-Sight (LOS) Propagation

* Occurs at frequencies **above 30 MHz**
* Requires a clear path between transmitter and receiver
* Limited by obstacles and Earth’s curvature
* Used in:

  * Mobile networks
  * Wi-Fi
  * Satellite communication
  * Radar systems

---

## 📊 Frequency Bands Used

| Band      | Frequency Range |
| --------- | --------------- |
| VLF       | 3 – 30 kHz      |
| LF        | 30 – 300 kHz    |
| MF        | 300 kHz – 3 MHz |
| HF        | 3 – 30 MHz      |
| VHF       | 30 – 300 MHz    |
| UHF       | 300 MHz – 3 GHz |
| Microwave | 3 – 300 GHz     |

---

## 🧠 Applications Covered

* Submarine communication
* AM / FM radio
* Television broadcasting
* Wi-Fi and mobile networks
* GPS
* Satellite systems
* Radar and astronomy

---

## 🛠️ Installation & Requirements
---

### 📥 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

```bash
python main.py
```

(Replace `main.py` with your actual file name)

---

## 🖥️ Technologies Used

* Python 3
* Tkinter (GUI)
* Matplotlib (Visualization)
* NumPy (Numerical operations)

---

## 👨‍🎓 Educational Use

This project is suitable for:

* Communication Systems courses
* Electromagnetic theory
* Wireless networks
* Engineering students
* Visual learning demonstrations

---

## 📜 License

This project is for **educational purposes**.

---

## ⭐ Acknowledgment

Developed as part of an academic project to visualize and understand
**Electromagnetic Wave Propagation** concepts.
