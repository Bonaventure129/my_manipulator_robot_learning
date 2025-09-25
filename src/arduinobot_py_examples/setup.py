import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'arduinobot_py_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*')))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ugbah-awele-bonaventure',
    maintainer_email='ugbah-awele-bonaventure@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'my_publisher =  arduinobot_py_examples.simple_publisher:main',
            'my_subscriber =  arduinobot_py_examples.simple_subscriber:main',
            'my_param =  arduinobot_py_examples.simple_parameter:main',
            'my_action_server =  arduinobot_py_examples.simple_action_server:main',
            'my_action_client =  arduinobot_py_examples.simple_action_client:main',
            'simple_moveit_interface =  arduinobot_py_examples.simple_moveit_interface:main',

        ],
    },
)
