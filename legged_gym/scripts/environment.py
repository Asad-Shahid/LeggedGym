import os
import numpy as np
from datetime import datetime
import sys

import isaacgym
from legged_gym.envs import *
from legged_gym.utils import get_args, task_registry
import torch

def environment(args):
    env, env_cfg = task_registry.make_env(name=args.task, args=args)
    _, _ = env.reset()
    for i in range(10000):
        actions = 2 * 0.5 * torch.rand(env.num_envs, env.num_actions) - 0.5
        env.step(actions)

if __name__ == '__main__':
    args = get_args()
    environment(args)
