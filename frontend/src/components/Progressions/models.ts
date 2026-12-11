export type Metric = "reps" | "seconds";

export interface SkillStep {
    id: number;
    order: number;
    name: string;
    description: string;
    metric: Metric;
    targetSets: number;
    targetValue: number;
    equipment: string;
}

export interface Skill {
    id: number;
    slug: string;
    name: string;
    description: string;
    steps: SkillStep[];
}

export interface UserSkill {
    id: number;
    skill: number;
    currentStep: number | null;
    isGoal: boolean;
    completedAt: string | null;
    streak: number;
    advanceAfter: number;
}

export interface StepLog {
    id: number;
    step: number;
    date: string;
    sets: number;
    value: number;
    notes: string;
    validated: boolean;
}

export interface LogResult extends StepLog {
    advanced: boolean;
    completed: boolean;
}

/* eslint-disable @typescript-eslint/no-explicit-any */
export const stepFromJson = (j: any): SkillStep => ({
    id: j.id, order: j.order, name: j.name, description: j.description, metric: j.metric,
    targetSets: j.target_sets, targetValue: j.target_value, equipment: j.equipment,
});

export const skillFromJson = (j: any): Skill => ({
    id: j.id, slug: j.slug, name: j.name, description: j.description,
    steps: (j.steps ?? []).map(stepFromJson),
});

export const userSkillFromJson = (j: any): UserSkill => ({
    id: j.id, skill: j.skill, currentStep: j.current_step, isGoal: j.is_goal,
    completedAt: j.completed_at, streak: j.streak, advanceAfter: j.advance_after,
});

export const logFromJson = (j: any): StepLog => ({
    id: j.id, step: j.step, date: j.date, sets: j.sets, value: j.value,
    notes: j.notes, validated: j.validated,
});

export const unitLabel = (m: Metric) => (m === "seconds" ? "s" : "reps");
export const targetLabel = (s: SkillStep) => `${s.targetSets} × ${s.targetValue} ${unitLabel(s.metric)}`;
