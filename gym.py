import gymnasium as gym

if __name__ == "__main__":
    env = gym.make("CartPole-v1", render_mode="human")
    obs, info = env.reset()  # ← Gymnasium devuelve (observación, info)
    total_reward = 0 
    
    for _ in range(200): 
        action = env.action_space.sample()
        # ← Gymnasium devuelve 5 valores: (obs, reward, terminated, truncated, info)
        obs, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
        if terminated or truncated:
            obs, info = env.reset()  # ← Reempaquetar también el reset
            
    env.close()
    print(f"Total reward: {total_reward}")  # ← f-string para evitar TypeError