from unittest.mock import patch

import pytest

from apps.slack.client import SlackClient
from apps.slack.tests.conftest import build_slack_response


@pytest.fixture
def users_info_response():
    return build_slack_response(
        {
            "ok": True,
            "user": {"name": "spengler", "profile": {"real_name": "Egon Spengler"}},
        }
    )


@pytest.mark.django_db
def test_slack_login_passes_workspace_id_as_team(make_organization_and_user_with_slack_identities, users_info_response):
    # Slack rejects a non-ID `team` with `team_not_found` once the workspace is on Enterprise Grid,
    # which made /complete/slack-login/ return 500. `team` must be the workspace ID, not the model.
    _, user, slack_team_identity, slack_user_identity = make_organization_and_user_with_slack_identities()
    slack_user_identity.cached_slack_login = None

    with patch.object(SlackClient, "users_info", return_value=users_info_response) as mock_users_info:
        assert slack_user_identity.slack_login == "spengler"

    mock_users_info.assert_called_once_with(user=slack_user_identity.slack_id, team=slack_team_identity.slack_id)


@pytest.mark.django_db
def test_update_profile_info_passes_workspace_id_as_team(
    make_organization_and_user_with_slack_identities, users_info_response
):
    _, user, slack_team_identity, slack_user_identity = make_organization_and_user_with_slack_identities()

    with patch.object(SlackClient, "users_info", return_value=users_info_response) as mock_users_info:
        slack_user_identity.update_profile_info()

    mock_users_info.assert_called_once_with(user=slack_user_identity.slack_id, team=slack_team_identity.slack_id)
