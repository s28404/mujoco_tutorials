import mujoco
import mujoco.viewer
import time

# Upewnij się, że nie wymuszasz EGL w kodzie!
model = mujoco.MjModel.from_xml_path("model.xml")
data = mujoco.MjData(model)

# To otworzy Twój stary, dobry ekran MuJoCo
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
        time.sleep(0.01)