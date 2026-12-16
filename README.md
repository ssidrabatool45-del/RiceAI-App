\# RiceAI – Rice Variety Classification Using CNNs



\## Project Overview



RiceAI is a deep learning-based image classification project that uses a Convolutional Neural Network (CNN) to identify different varieties of rice from images.



The project aims to support agricultural quality control by automating rice variety classification through computer vision and deep learning techniques.



The trained model classifies rice images into five categories:

\- Arborio

\- Basmati

\- Ipsala

\- Jasmine

\- Karacadag



A Streamlit web application is also developed to allow users to upload rice images and receive predictions from the trained CNN model.



\## Project Objectives



\- Develop a CNN model for rice variety classification.

\- Perform data preprocessing and exploratory data analysis.

\- Apply image augmentation to improve model generalization.

\- Train and evaluate the deep learning model.

\- Compare model performance using evaluation metrics.

\- Develop an interactive Streamlit application for image classification.



\## Dataset



The project uses a rice image dataset containing five rice varieties.



| Rice Variety | Number of Images |

|---|---:|

| Arborio | 15,000 |

| Basmati | 15,000 |

| Ipsala | 15,000 |

| Jasmine | 15,000 |

| Karacadag | 15,000 |

| \*\*Original Total\*\* | \*\*75,000\*\* |



After duplicate removal, the dataset contained \*\*74,703 images\*\*.



The dataset was divided into:

\- Training: 52,292 images

\- Validation: 11,205 images

\- Testing: 11,206 images



\## Methodology



\### 1. Data Preprocessing

\- Image resizing to 224 × 224 pixels.

\- Conversion of images into RGB format.

\- Pixel normalization using division by 255.

\- Duplicate image detection and removal.

\- Dataset splitting into training, validation, and testing sets.



\### 2. Data Augmentation



The following augmentation techniques were applied:

\- Random horizontal flipping.

\- Random rotation.

\- Random zooming.



These techniques help the model learn different image variations.



\### 3. CNN Model Architecture



The improved CNN model consists of:



\- Four convolutional blocks.

\- Batch Normalization.

\- ReLU activation.

\- Max Pooling layers.

\- Global Average Pooling.

\- Dropout regularization.

\- Fully connected output layer with five classes.

\- Softmax activation for classification.



The model was trained using the Adam optimizer.



\## Model Results



The improved CNN model achieved the following test performance:



| Evaluation Metric | Result |

|---|---:|

| Test Accuracy | 97.79% |

| Test Loss | 0.0693 |



Additional evaluation results are available in the `results` folder.



These include:

\- Model comparison results.

\- Classification report.

\- Final model evaluation results.

\- Confusion matrix.

\- Training and validation curves.



\## Streamlit Web Application



The project includes an interactive Streamlit application.



Users can:

1\. Upload a rice image.

2\. Preview the uploaded image.

3\. Get the predicted rice variety.

4\. View class-wise prediction scores.

5\. See a warning when prediction confidence is low.



\## Technologies Used



\- Python

\- TensorFlow / Keras

\- Convolutional Neural Networks (CNN)

\- NumPy

\- Pandas

\- Matplotlib

\- Seaborn

\- Streamlit

\- Pillow

\- Jupyter Notebook

\- Google Colab



\## Project Structure



```text

RiceAI-App/

│

├── app/

│   ├── app.py

│   ├── improved\_rice\_cnn.keras

│   └── requirements.txt

│

├── notebooks/

│   └── CNN\_PROJECT\_DL (1).ipynb

│

├── results/

│   ├── model\_comparison.csv

│   ├── final\_classification\_report.csv

│   ├── final\_model\_results.csv

│   ├── final\_confusion\_matrix.png

│   └── improved\_training\_curves.png

│

├── RiceAI\_Project\_Presentation.pptx

├── README.md

└── .gitignore

```



\## How to Run the Application



\### Step 1: Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### Step 2: Navigate to the Project



```bash

cd RiceAI-App

```



\### Step 3: Create a Virtual Environment



```bash

python -m venv venv

```



\### Step 4: Activate the Virtual Environment



\*\*Windows PowerShell:\*\*



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### Step 5: Install Dependencies



```bash

pip install -r app/requirements.txt

```



\### Step 6: Run the Streamlit Application



```bash

streamlit run app/app.py

```



The application will open in your web browser.



\## Limitations



\- The model is trained to classify only five specific rice varieties.

\- It may assign a rice variety to an image that does not contain rice.

\- Prediction confidence should be interpreted carefully.

\- Model performance may vary with image quality, lighting, and backgrounds.



\## Conclusion



RiceAI demonstrates how deep learning and computer vision can be applied to agricultural image classification.



The improved CNN model achieved 97.79% test accuracy, demonstrating strong classification performance across the five rice varieties.



The Streamlit application provides a simple interface for using the trained model and exploring its predictions.



\## Project Team



\- Sidra Batool

\- Amna Nadeem

