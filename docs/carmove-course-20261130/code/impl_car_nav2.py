    async def send_goal(self, x: float, y: float, yaw: float) -> dict[str, Any]:
        x = self._number(x, "x")
        y = self._number(y, "y")
        yaw = self._number(yaw, "yaw")
        async with self._lock:
            if self._goal_process and self._goal_process.returncode is None:
                raise RuntimeError("a navigation goal is already active")
            qz, qw = self._quaternion_z_w(yaw)
            message = json.dumps({
                "pose": {
                    "header": {"frame_id": "map"},
                    "pose": {
                        "position": {"x": x, "y": y, "z": 0.0},
                        "orientation": {"x": 0.0, "y": 0.0, "z": qz, "w": qw},
                    },
                },
            })
            command = (
                "ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
                f"{shlex.quote(message)}"
            )
            self._goal_process = await asyncio.create_subprocess_exec(
                "/bin/bash",
                "-lc",
                self._ros_shell(f"exec {command}"),
                cwd=str(self.settings.model_workdir),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                env=os.environ.copy(),
                start_new_session=True,
            )
            self.state = NavigationState(
