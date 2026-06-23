const { test, expect } = require('@playwright/test');

test.describe('AI Resume Skill Matcher', () => {
  test('analyzes resume and shows match results', async ({ page }) => {
    await page.goto('/');

    await expect(page.getByText('AI-Based Resume Skill Matcher')).toBeVisible();

    const textareas = page.locator('textarea');
    await expect(textareas).toHaveCount(2);

    await textareas.nth(0).fill(
      'Experienced Python developer with hands-on experience in FastAPI, SQL, Streamlit, Git, and data analysis. Built APIs, dashboards, and automation tools for internal business teams. Strong communication and problem-solving skills with agile delivery experience.'
    );

    await textareas.nth(1).fill(
      'We are looking for a Python developer with FastAPI, SQL, Docker, Azure, communication skills, and experience building analytics APIs. Knowledge of Git and agile delivery is preferred.'
    );

    await page.getByRole('button', { name: 'Analyze Match' }).click();

    await expect(page.getByText('Match Score')).toBeVisible();
    await expect(page.getByText('Matched Skills')).toBeVisible();
    await expect(page.getByText('Missing Skills')).toBeVisible();
    await expect(page.getByText('Suggestions')).toBeVisible();

    await expect(page.locator('.matched-chip').filter({ hasText: /^python$/ })).toBeVisible();
    await expect(page.locator('.matched-chip').filter({ hasText: /^fastapi$/ })).toBeVisible();
    await expect(page.locator('.missing-chip').filter({ hasText: /^azure$/ })).toBeVisible();
    await expect(page.locator('.missing-chip').filter({ hasText: /^docker$/ })).toBeVisible();
  });

  test('shows validation error when fields are empty', async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', { name: 'Analyze Match' }).click();

    await expect(
      page.getByText('Both the resume and job description are required.')
    ).toBeVisible();
  });
});
