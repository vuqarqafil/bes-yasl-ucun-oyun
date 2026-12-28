import torch,sys,json,time,os
torch.jit.script=lambda f=None,*a,**k:(f if f is not None else (lambda g:g))
torch.set_num_threads(4)
from voxcpm.core import VoxCPM
from voxcpm.model.voxcpm2 import LoRAConfig
import soundfile as sf,numpy as np
c=json.load(open('/opt/tts/anadil/lora_config.json')).get('lora_config',{})
def load(): return VoxCPM.from_pretrained('/opt/tts/vox',load_denoiser=False,optimize=False,lora_config=LoRAConfig(**c),lora_weights_path='/opt/tts/anadil/lora_weights.safetensors')
