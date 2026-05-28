import gymnasium as gym
from stable_baselines3 import PPO
import time
import os

model_path = "model/autonomous_driving_model.zip"

if not os.path.exists(model_path):
    raise FileNotFoundError("Model file not found")

env = gym.make("CarRacing-v3", render_mode="human")

model = PPO.load(model_path)

obs, info = env.reset()

for _ in range(1000):
    action, _states = model.predict(obs)
    obs, reward, terminated, truncated, info = env.step(action)

    if terminated or truncated:
        obs, info = env.reset()

env.close()

print("Simulation finished!")