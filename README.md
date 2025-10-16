# 🧠 Zero-Shot Object Detection using Grounding DINO  
### 👩‍💻 *Capstone Project by Suhani Garg*  
📍 *Minor in Data Science and Machine Learning from CCE, IIT Mandi*  
📅 *October 2025*  

---

## 🚀 Overview  

This project explores **Zero-Shot Object Detection** using the **Grounding DINO** model — a powerful vision-language transformer that detects objects in images based solely on **natural language prompts**, without any fine-tuning.  

The goal was to build a **complete inference and evaluation pipeline**, analyze model behavior across various prompt types, and identify **failure modes** through both qualitative and quantitative evaluations.

---

## 🎯 Objectives  

- Create a subset of the **COCO val2017** dataset (100 images).  
- Run **zero-shot inference** using pretrained Grounding DINO (Swin-T backbone).  
- Evaluate model detections both **qualitatively (visuals)** and **quantitatively (recall, precision)**.  
- Analyze **failure modes** such as over-detection, missing attributes, and relational understanding gaps.  

---

## 🧩 Project Structure

```
complete_project_folder/
│
├── dataset/
│   ├── instances_val_subset.json
│   ├── prompts.txt
│   ├── prompts_auto.txt
│   └── val_subset/
│
├── results_auto/
│   ├── detections.json
│   └── images/
│
├── supporting_files/
│   ├── prepare_subset.py
│   ├── filter_annotations.py
│   └── generate_prompts.py
│
├── gdino_pipeline.ipynb
├── requirements.txt
└── README.md
```


---

## 🛠️ Implementation Details  

### 🔹 **Model**
- **Grounding DINO (Swin-T backbone)** — a zero-shot object detector combining **text and vision encoders** to understand prompts and image context.

### 🔹 **Environment**
- IDE: **Visual Studio Code**
- Language: **Python 3.10**
- Libraries: **PyTorch**, **OpenCV**, **Matplotlib**, **Pandas**
- Runtime: **CPU**

### 🔹 **Supporting Scripts**
| Script | Description |
|--------|--------------|
| `prepare_subset.py` | Creates a smaller COCO subset (val_subset of 100 images). |
| `filter_annotations.py` | Filters COCO annotations to generate `instances_val_subset.json`. |
| `generate_prompts.py` | Automatically generates optimized prompts from annotations. |
| `gdino_pipeline.ipynb` | The main notebook for inference, visualization, and evaluation. |

---

## 🧠 Methodology  

1. **Data Preparation:**  
   Created a subset of 100 images and corresponding annotations from COCO val2017.  

2. **Prompt Engineering:**  
   Used a mix of *descriptive, synonym, multi-object,* and *relational* prompts to test model generalization.  

3. **Inference Pipeline:**  
   Ran the Grounding DINO model on the subset and generated visual results with bounding boxes and confidence scores.  

4. **Quantitative Evaluation:**  
   Computed approximate precision and recall for key categories using generated detections.  

5. **Failure Mode Analysis:**  
   Identified consistent failure patterns such as over-detection and lack of attribute comprehension.  

---

## 📊 Results Summary  

| Category | Ground Truth (GT) | Predicted | Recall | Precision |
|-----------|------------------|------------|---------|------------|
| Person | 143 | 212 | 1.00 | 0.67 |
| Car | 49 | 60 | 1.00 | 0.82 |
| Chair | 30 | 61 | 1.00 | 0.49 |
| Horse | 9 | 45 | 1.00 | 0.20 |
| Broccoli | 21 | 31 | 1.00 | 0.68 |
| Spoon | 11 | 14 | 1.00 | 0.79 |
| Bird | 9 | 13 | 1.00 | 0.69 |

### 🧾 Key Observations  
✅ Strong recall across all categories.  
⚠️ Low precision in certain classes (e.g., *horse*, *chair*) due to over-detection.  
💬 Descriptive and relational prompts performed inconsistently.  

---

## ❌ Failure Mode Analysis  

| Failure Type | Observation |
|---------------|--------------|
| **Over-detection / False Positives** | The *horse* class showed extreme over-detection (precision 0.20). |
| **Ignoring Attributes** | Prompts like *“small brown dog”* ignored attributes such as color or context. |
| **Broad Prompts Bias** | “Furniture” detected only sofas, ignoring other relevant items. |
| **Relational Prompts** | “A person holding a cup” failed to capture spatial/semantic relation — separate detections instead. |
| **Absent Categories** | False positives for “elephant” when no such object existed. |

---

## 🧩 Key Learnings  

- Handling COCO annotations and dataset filtering in Python.  
- Designing modular pipelines with reusable scripts.  
- Evaluating zero-shot models beyond accuracy — understanding *failure modes* and *semantic reasoning limits*.  
- Building structured and interpretable ML experiments.  

---

## ⚙️ Setup Instructions  

```bash
# Create environment
conda create -n groundingdino python=3.10
conda activate groundingdino

# Install dependencies
pip install -r requirements.txt

# Run Jupyter
jupyter notebook gdino_pipeline.ipynb

```

## 📷 Example Outputs  

### 🖼️ Sample Inference Results:
- **Object:** “dog” → ✅ Correct with *0.93* confidence  
- **Object:** “puppy” → ✅ *0.81* confidence  
- **Object:** “hound” → ✅ *0.92* confidence  

📊 *Synonym prompts show similar bounding results but varying confidence levels — a sign of strong linguistic generalization.*

---

## 🧾 References
- 🔗 [Grounding DINO Official GitHub](https://github.com/IDEA-Research/GroundingDINO)
- 🔗 [COCO Dataset](https://cocodataset.org/#home)
- 📚 [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)

---

## 👩‍💻 Author
**Suhani Garg**  
🎓 *B.Tech in Robotics and AI — J.C. Bose University of Science and Technology, YMCA*  
🎓 *Minor in Data Science & Machine Learning — IIT Mandi (Masai School)*  

💡 Passionate about **Machine Learning**, **Computer Vision**, and **Generative AI**  
📬 [Connect with me on LinkedIn](https://www.linkedin.com/in/suhani-garg-1441a6228/)  

⭐ *If you found this project interesting, give it a star on GitHub and share your feedback!*
