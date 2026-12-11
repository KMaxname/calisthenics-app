import axios from "axios";
import { ApiPath } from "@/core/lib/consts";
import { fetchAll } from "@/core/lib/requests";
import { makeHeader, makeUrl } from "@/core/lib/url";
import {
    LogResult, logFromJson, Skill, skillFromJson, StepLog, UserSkill, userSkillFromJson,
} from "./models";

export const getSkills = (): Promise<Skill[]> =>
    fetchAll(makeUrl(ApiPath.API_SKILL_PATH), skillFromJson);

export const getUserSkills = (): Promise<UserSkill[]> =>
    fetchAll(makeUrl(ApiPath.API_USER_SKILL_PATH), userSkillFromJson);

export const getStepLogs = (skillId: number): Promise<StepLog[]> =>
    fetchAll(makeUrl(ApiPath.API_STEP_LOG_PATH, { query: { skill: skillId } }), logFromJson);

export const startSkill = async (skill: number, currentStep: number): Promise<UserSkill> => {
    const r = await axios.post(
        makeUrl(ApiPath.API_USER_SKILL_PATH),
        { skill, current_step: currentStep },
        { headers: makeHeader() },
    );
    return userSkillFromJson(r.data);
};

export const setCurrentStep = async (id: number, currentStep: number): Promise<UserSkill> => {
    const r = await axios.patch(
        makeUrl(ApiPath.API_USER_SKILL_PATH, { id }),
        { current_step: currentStep },
        { headers: makeHeader() },
    );
    return userSkillFromJson(r.data);
};

export const logStep = async (step: number, sets: number, value: number, notes = ""): Promise<LogResult> => {
    const r = await axios.post(
        makeUrl(ApiPath.API_STEP_LOG_PATH),
        { step, sets, value, notes },
        { headers: makeHeader() },
    );
    return { ...logFromJson(r.data), advanced: r.data.advanced, completed: r.data.completed };
};
