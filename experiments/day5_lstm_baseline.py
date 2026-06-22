#!/usr/bin/env python
# coding: utf-8

# ## import

# In[3]:


import torch
import torch.nn as nn
import numpy as np
import pandas as pd
import wfdb
from torch.utils.data import Dataset,DataLoader
from pathlib import Path
from sklearn.model_selection import train_test_split
from scipy.signal import resample


# ## Dataset

# In[4]:


class ECGDataset(Dataset):
    def __init__(self,signals,labels):
        self.signals = torch.tensor(signals,dtype = torch.float32)
        self.labels = torch.tensor(labels,dtype = torch.long)
    def __len__(self):
        return len(self.labels)
    def __getitem__(self,idx):
        x = self.signals[idx].clone()
        x = (x - x.mean()) / (x.std() + 1e-8)
        return x,self.labels[idx]


# ## data preparation

# In[8]:


Data_dir = Path("data/cinc2017")
train_dir = Data_dir / "training2017"
refs = pd.read_csv(Data_dir/"REFERENCE.csv",header = None,names=["record","label"])

label_map ={"N":0,"A":1,"O":2,"~":3}
segment_length = 1500

signals,labels = [],[]

for _,row in refs.iterrows():  #return (line number,data) iterrows:travel through the line.
    label_char = str(row["label"]).strip()
    if label_char not in label_map:
        continue
    record_dir = train_dir/str(row["record"].strip())
    record = wfdb.rdrecord(str(record_dir))
    sig = record.p_signal[:,0]
    sig = resample(sig,segment_length).astype(np.float32)
    signals.append(sig.reshape(1,-1))
    labels.append(label_map[label_char])

signals = np.stack(signals)
labels = np.array(labels,dtype = np.int64)
print(f"Loading completed:{len(labels)} records,signal shape:{signals.shape}")


# ## split data and DataLoader

# In[9]:


train_x,val_x,train_y,val_y = train_test_split(
    signals,labels,test_size=0.2,random_state=42,stratify=labels)

train_dataset = ECGDataset(train_x,train_y)
val_dataset = ECGDataset(val_x,val_y)

train_loader = DataLoader(train_dataset,batch_size=32,shuffle=True)
val_loader = DataLoader(val_dataset,batch_size=32,shuffle=True)

print(f"Training set:{len(train_dataset)},Verification set:{len(val_dataset)}")


# ## define CNN

# In[27]:


class ECGCNN(nn.Module):
    def __init__(self,n_classes=4):
        super().__init__()
        self.conv1 = nn.Conv1d(1,16,kernel_size=5,padding=2)
        self.bn1 = nn.BatchNorm1d(16)
        self.conv2 = nn.Conv1d(16,32,kernel_size=5,padding=2)
        self.bn2 = nn.BatchNorm1d(32)
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(32,n_classes)

    def forward(self,x):
        x = torch.relu(self.bn1(self.conv1(x)))
        x = torch.relu(self.bn2(self.conv2(x)))
        x = self.pool(x)
        x = x.squeeze(-1)
        return self.fc(x)



# ## define LSTM

# In[12]:


class ECGLSTM(nn.Module):
    def __init__(self,n_classes=4,hidden_size=128,n_layers=2):
        super().__init__()
        self.lstm = nn.LSTM(1,hidden_size,n_layers,batch_first=True,bidirectional=True)  #(B,T,C) -- (B,T,hidden_size*2)
        self.fc = nn.Linear(hidden_size*2,n_classes)

    def forward(self,x):
        x = x.permute(0,2,1)   #(B,C,T) --(B,T,C)
        out,_=self.lstm(x)     #out:(B,T,hidden_size*2)
        out = out[:,-1,:]      #out:(B,hidden_size*2)
        return self.fc(out)


# ## define training

# In[28]:


def train_model(model,train_loader,val_loader,epochs=20,lr=1e-3):
    device = torch.device("mps"if torch.backends.mps.is_available() else"cpu")
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(),lr=lr)

    best_val_acc=0.0
    for epoch in range(1,epochs+1):
        model.train()
        train_loss,train_correct,train_total=0.0,0,0
        for x,y in train_loader:
            x,y = x.to(device),y.to(device)
            optimizer.zero_grad()
            out = model(x)
            loss = criterion(out,y)  # get the average loss
            loss.backward()
            optimizer.step()
            train_loss+=loss.item()*y.size(0)
            train_correct+=(out.argmax(1)==y).sum().item()   #out:(B,n_classes) argmax(1):where is max inn_classes
            train_total+=y.size(0)

        model.eval()
        val_loss,val_correct,val_total=0.0,0,0
        with torch.no_grad():
            for x,y in val_loader:
                x,y=x.to(device),y.to(device)
                out = model(x)
                loss = criterion(out,y)
                val_loss+=loss.item()*y.size(0)
                val_correct+=(out.argmax(1)==y).sum().item()
                val_total+=y.size(0)

        train_losses=train_loss/train_total
        val_losses=val_loss/val_total
        train_acc=train_correct/train_total
        val_acc=val_correct/val_total


        print(f"Epoch{epoch:2d}/{epochs}  |  train_loss={train_losses:.4f} train_acc={train_acc:.4f} val_loss={val_losses:.4f} val_acc={val_acc:.4f}")

        if val_acc>best_val_acc:
            best_val_acc=val_acc

    print(f"The best val_acc:{best_val_acc:.4f}")
    return best_val_acc


# ## CNN

# In[29]:


print("=" *50)
print("training CNN")
print("=" *50)
cnn = ECGCNN()
cnn_acc = train_model(cnn,train_loader,val_loader,epochs=20)


# ## LSTM

# In[30]:


print("="*50)
print("training LSTM")
print("="*50)
lstm = ECGLSTM()
lstm_acc = train_model(lstm,train_loader,val_loader,epochs=20)


# ## Comparison

# In[31]:


print("\n" + "=" * 50)
print("CNN vs LSTM comparison")
print("="*50)
print(f"CNN best val_acc:{cnn_acc:.4f}")
print(f"LSTM best val_acc:{lstm_acc:.4f}")
print(f"Gap:{cnn_acc - lstm_acc:.4f}")


# ## Draw CNN Confusion Matrix

# In[32]:


from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")

cnn.eval()
all_preds, all_labels = [], []
with torch.no_grad():
    for x, y in val_loader:
        x = x.to(device)
        out = cnn(x)
        preds = out.argmax(1).cpu().numpy()
        all_preds.extend(preds)
        all_labels.extend(y.numpy())

cm = confusion_matrix(all_labels, all_preds)
disp = ConfusionMatrixDisplay(cm, display_labels=["Normal", "AF", "Other", "Noisy"])
disp.plot()
plt.title("CNN Confusion Matrix")
plt.show()


# ## Draw LSTM Confusion Matrix

# In[33]:


lstm.eval()
all_preds = []
all_labels = []
with torch.no_grad():
    for x, y in val_loader:
        x = x.to(device)
        out = lstm(x)
        preds = out.argmax(1).cpu().numpy()
        all_preds.extend(preds)
        all_labels.extend(y.numpy())

cm = confusion_matrix(all_labels, all_preds)
disp = ConfusionMatrixDisplay(cm, display_labels=["Normal", "AF", "Other", "Noisy"])
disp.plot()
plt.title("LSTM Confusion Matrix")
plt.show()


# ## Draw a few LSTM predicts the wrong waveform

# In[34]:


# 找到 LSTM 预测错的样本
misclassified = []
lstm.eval()
with torch.no_grad():
    batch_idx = 0
    for x, y in val_loader:
        x = x.to(device)
        out = lstm(x)
        preds = out.argmax(1).cpu()
        for j in range(len(y)):
            if preds[j] != y[j]:
                misclassified.append((batch_idx, j, y[j].item(), preds[j].item()))
                if len(misclassified) >= 5:
                    break
        if len(misclassified) >= 5:
            break
        batch_idx += 1

# 画波形
label_names = ["Normal", "AF", "Other", "Noisy"]
fig, axes = plt.subplots(len(misclassified), 1, figsize=(10, 2 * len(misclassified)))
for idx, (batch_idx, sample_idx, true_label, pred_label) in enumerate(misclassified):
    x_sample = val_dataset[batch_idx * 32 + sample_idx][0].numpy().squeeze()
    axes[idx].plot(x_sample)
    axes[idx].set_title(f"True: {label_names[true_label]}, Pred: {label_names[pred_label]}", color="red")
plt.tight_layout()
plt.show()

