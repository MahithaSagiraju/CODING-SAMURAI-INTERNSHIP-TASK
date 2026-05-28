import gymnasium as gym
from stable_baselines3 import PPO
import os
import sys

timesteps = 10000

if len(sys.argv) > 1:
    timesteps = int(sys.argv[1])

env = gym.make("CarRacing-v3")

model = PPO(
    "CnnPolicy",
    env,
    verbose=1
)

model.learn(total_timesteps=timesteps)

os.makedirs("model", exist_ok=True)

model.save("model/autonomous_driving_model")

print("Training completed successfully!")