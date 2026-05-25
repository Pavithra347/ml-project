# -- FACE FUSION --
    
    git clone → create venv → install requirements → add model → run app

## Cloning process:
- For cloning you need to have git using this link download git https://git-scm.com/downloads
- Open a terminal / command prompt and run:
        git clone https://github.com/<your-username>/<your-repo-name>.git
- Then  cd face-fusion and follow steps given below: 


### ---TO RUN ENTIRE REPO LOACALLY---

## Requirements for Face Swap Project
- For this project Python 3.9 – 3.11 (Recommended: 3.10)
- You can download python from this link: https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe
- Then follow these instructions ☑ Add Python 3.10 to PATH , then check python version
   using  
    Then use terminal
    python --version
-  Follow these steps:
    py -3.10 -m venv venv
    venv\Scripts\activate
    while running the above command if you get this {cannot be loaded because running scripts is disabled on this system.}
    then Open PowerShell Right-click Run as administrator and paste this:
    "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" and enter y.    
- You can find something like (venv) befoe your file path.
  Finally, run  pip install --upgrade pip
                pip install -r requirements.txt
-You may come across error: Microsoft Visual C++ 14.0 or greater is required.

### Download Build cpp tools 
    This project is written entirely in Python and does not contain any custom C++ code.
    However, some of the Python libraries used internally rely on native C++ backends for performance.
    https://visualstudio.microsoft.com/visual-cpp-build-tools/
    
- 1.Open the link above
  2.Click Download Build Tools
  3.Run the installer
  4.Select the following workload:
       Desktop development with C++
  5.Ensure these components are checked:
    MSVC v14.x (C++ compiler)
    Windows 10/11 SDK
    C++ CMake tools (optional but recommended)
  6.Click Install and launch after installation
  7.Restart your system (recommended)


- This project requires the following pretrained models.

## 1. Face Detection & Recognition Model (buffalo_l)

- File: buffalo_l.zip
- Source: https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip
- Extract the downloaded file to C:\users\face_fusion\venv\insightface file.

Required files inside the folder:
- det_10g.onnx
- w600k_r50.onnx
- 2d106det.onnx
- genderage.onnx

This model is loaded automatically by:
FaceAnalysis(name="buffalo_l")


## 2. Face Swap Model (InSwapper)

- File: inswapper_128.onnx
- Format: ONNX
- source: https://huggingface.co/ezioruan/inswapper_128.onnx/blob/main/inswapper_128.onnx

Extract the downloaded file to project file(face_fusion) directly.

## 3. How to run face swap code

- Run app.py file which will generate link for localhost http://127.0.0.1:7860 using this link you 
  can find a webpage you can use any two images and get output using this model.


## Flow of the project:

    Input Images
        ↓
    Face Detection (buffalo_l)
        ↓
    Face Alignment & Embedding
        ↓
    Identity Transfer (inswapper_128)
        ↓
    Seamless Blending
        ↓
    Final Swapped Image
    