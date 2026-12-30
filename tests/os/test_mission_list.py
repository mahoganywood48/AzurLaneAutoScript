from unittest.mock import Mock

from module.os.tasks.daily import OpsiDaily
from module.testing.screenshot import image


@image('os_mission/dim_view_boss_en.png', server='en')
def test_stop_when_only_dim_view_and_boss(main: OpsiDaily):
    # Slot 1-3: View is transparent, slot 4: monthly BOSS
    # The image never changes, so taking a new screenshot does nothing
    main.device.screenshot = Mock()
    # No button should be clicked, stop at once instead of looping forever
    main.device.click = Mock(side_effect=AssertionError('clicked a button'))
    # These need other pages, not the mission list
    main.os_mission_overview_accept = Mock(side_effect=[False, AssertionError('second round')])
    main.os_mission_quit = Mock()
    main.tuning_sample_use = Mock()
    main.zone_init = Mock()
    main.is_in_opsi_explore = Mock(return_value=False)
    main.config.task_delay = Mock()

    main.os_daily()

    main.config.task_delay.assert_called_once_with(server_update=True)
