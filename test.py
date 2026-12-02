from hello_agents.core.config import Config

cof = Config(
    debug=True,
    default_model='deepseek'
)


print(list(cof.to_dict().items()[:3]))


# 大部分内容在agent的component上面，里面包含多个自定义的与Harness相关的类
# simple_agent.run(): self._events()
# self._events: self._run_loop()
# self._run_loop(): turn_events()
# turn_events(): for step in range(iterations)