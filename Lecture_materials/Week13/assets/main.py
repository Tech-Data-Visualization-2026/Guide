# -*- coding: utf-8 -*-
# 쓰기 가능한 폴더에서 실행: python main.py
# requirements.txt의 패키지 필요, 장표에 표시한 실행 블록 전체를 장표 순서대로 담음

# 002 손글씨 숫자 표의 행·열과 탐색 질문
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.size'] = 18
from sklearn.datasets import load_digits
digits = load_digits()
X = digits.data
y = digits.target
print(X.shape, y.shape)
print(digits.images[0].astype(int))
print(X[0, :8].astype(int), y[0])
fig, ax = plt.subplots(figsize=(4, 4))
ax.imshow(digits.images[0], cmap='binary')

# 005 PCA가 계산한 점 200개의 주성분 축
from sklearn.decomposition import PCA
rng = np.random.RandomState(1)
pts = np.dot(rng.rand(2, 2), rng.randn(2, 200)).T
pca = PCA(n_components=2).fit(pts)
print(pca.mean_.round(3), pca.explained_variance_.round(3))
print(pca.components_.round(3))
fig, ax = plt.subplots(figsize=(10, 4.2))
ax.scatter(pts[:, 0], pts[:, 1], alpha=0.3)
arrow = dict(arrowstyle='->', lw=3)
for var, vec in zip(pca.explained_variance_, pca.components_):
    end = pca.mean_ + vec * 2 * np.sqrt(var)
    ax.annotate('', end, pca.mean_, arrowprops=arrow)
ax.axis('equal')

# 006 축 2개를 모두 남긴 변환: 점 구름의 회전
pts2 = pca.transform(pts)
print(pts[0].round(3), '->', pts2[0].round(3))
d1 = np.sqrt(((pts[0] - pts[1]) ** 2).sum())
d2 = np.sqrt(((pts2[0] - pts2[1]) ** 2).sum())
print(d1.round(3), d2.round(3))
fig, axes = plt.subplots(1, 2, figsize=(13, 4.2))
for ax, xy in zip(axes, [pts, pts2]):
    ax.scatter(xy[:, 0], xy[:, 1], alpha=0.3)
    ax.scatter(xy[:2, 0], xy[:2, 1], color='red')
    ax.axis('equal')
axes[0].set(xlabel='feature 1', ylabel='feature 2', title='pts')
axes[1].set(xlabel='component 1', ylabel='component 2', title='pts2')

# 007 축 1 하나로의 투영: 남는 숫자 z와 다시 그린 위치 back
pca1 = PCA(n_components=1).fit(pts)
z = pca1.transform(pts)
back = pca1.inverse_transform(z)
print(z.shape, z[0].round(3), back[0].round(3))
print(np.sqrt(((pts[0] - back[0]) ** 2).sum()).round(3))
print(pca1.mean_.round(3), pca1.components_.round(3))
fig, axes = plt.subplots(1, 2, figsize=(13, 4))
axes[0].scatter(z[:, 0], [0] * len(z), alpha=0.3)
axes[0].set(yticks=[], xlabel='z (axis 1 coordinate)')
axes[1].scatter(pts[:, 0], pts[:, 1], alpha=0.2, label='pts')
axes[1].scatter(back[:, 0], back[:, 1], alpha=0.8, label='back')
axes[1].legend()
axes[1].axis('equal')

# 008 64차원 숫자 이미지의 PCA 2차원 산점도
pca2 = PCA(n_components=2)
proj = pca2.fit_transform(X)
same = pca2.transform(X)
print(X.shape, '->', proj.shape, np.abs(proj - same).max().round(6))
print(proj[0].round(1), y[0])
fig, ax = plt.subplots(figsize=(7, 6))
ax.scatter(proj[:, 0], proj[:, 1], c=y, cmap='tab10',
           s=10, alpha=0.5)
for d in range(10):
    cx, cy = np.median(proj[y == d], axis=0)
    ax.text(cx, cy, str(d), fontsize=26, weight='bold')
ax.set(xlabel='component 1', ylabel='component 2')

# 009 설명 분산 비율: 두 축이 담은 퍼짐의 몫
pca64 = PCA().fit(X)
ratio = pca64.explained_variance_ratio_
cum = np.cumsum(ratio)
print(ratio[:3].round(3))
print(cum[[1, 9]].round(3), np.argmax(cum >= 0.9) + 1)
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(np.arange(1, 65), cum)
ax.axhline(0.9, color='gray', ls='--')
ax.set(xlabel='number of components',
       ylabel='cumulative explained variance')

# 012 같은 값 6개의 k-평균 반복을 코드로 확인
v = np.array([1, 2, 3, 8, 9, 10])
c = np.array([1.0, 2.0])
for step in (1, 2, 3):
    label = np.abs(v[:, None] - c).argmin(axis=1)
    c = np.array([v[label == k].mean() for k in (0, 1)])
    print(step, label, c)
from sklearn.cluster import KMeans
km_v = KMeans(n_clusters=2, random_state=0)
km_v.fit(v.reshape(-1, 1))
print(km_v.labels_, km_v.cluster_centers_.ravel())

# 013 숫자 이미지 k-평균 10군집의 중심 이미지
km = KMeans(n_clusters=10, random_state=0)
clusters = km.fit_predict(X)
print(km.cluster_centers_.shape, clusters[:10])
fig, axes = plt.subplots(2, 5, figsize=(10, 4.6))
for k, ax in enumerate(axes.flat):
    center = km.cluster_centers_[k].reshape(8, 8)
    ax.imshow(center, cmap='binary')
    ax.set(xticks=[], yticks=[], title='cluster ' + str(k))

# 014 군집 번호와 실제 숫자의 교차표
import pandas as pd
tab = pd.crosstab(clusters, y, rownames=['cluster'],
                  colnames=['digit'])
print(tab)
