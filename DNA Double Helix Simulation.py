import matplotlib.pyplot as plt
import numpy as np

# 1. Parâmetros e dados das hélices (mesma lógica do seu código original)
t = np.linspace(0, 8 * np.pi, 400)

# Coordenadas X, Y, Z da primeira e segunda fita
x1, y1, z1 = np.cos(t), np.sin(t), t / 4
x2, y2, z2 = np.cos(t + np.pi), np.sin(t + np.pi), t / 4

# 2. Configuração da figura 3D com fundo escuro
fig = plt.figure(figsize=(8, 8), facecolor="black")
ax = fig.add_subplot(111, projection="3d", facecolor="black")

# 3. Desenho das fitas principais (substituindo os Tubes do vedo por linhas mais espessas)
ax.plot(x1, y1, z1, color="red", linewidth=3.5, label="Fita 1")
ax.plot(x2, y2, z2, color="cyan", linewidth=3.5, label="Fita 2")

# 4. Desenho das pontes/barras conectando as fitas (substituindo os Lines do vedo)
for i in range(0, len(t), 12):
    ax.plot(
        [x1[i], x2[i]],
        [y1[i], y2[i]],
        [z1[i], z2[i]],
        color="white",
        linewidth=1.5,
        alpha=0.8,
    )

# 5. Estilização do cenário para combinar com o visual original
# Remove os fundos cinzas dos eixos e ajusta as cores das linhas de grade
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False

ax.xaxis.pane.set_edgecolor("black")
ax.yaxis.pane.set_edgecolor("black")
ax.zaxis.pane.set_edgecolor("black")

ax.tick_params(colors="white")
ax.xaxis.label.set_color("white")
ax.yaxis.label.set_color("white")
ax.zaxis.label.set_color("white")

# Rótulos dos eixos
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Exibe o gráfico interativo
plt.show()
