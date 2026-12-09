import mujoco

model = mujoco.MjModel.from_xml_path("vendor/mujoco_menagerie/franka_emika_panda/scene.xml")
data = mujoco.MjData(model)

for _ in range(1000):
    mujoco.mj_step(model, data)

print("Joints:", model.njnt)
print("Actuators:", model.nu)
print("Joint 1 angle:", round(data.qpos[0], 3))