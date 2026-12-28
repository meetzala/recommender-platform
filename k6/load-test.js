import http from 'k6/http';
import { check, sleep } from 'k6';
import { Counter, Rate } from 'k6/metrics';

export const errorRate = new Rate('errors');

export const options = {
  stages: [
    { duration: '1m', target: 50 },
    { duration: '2m', target: 50 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<2000'],
    http_req_failed: ['rate<0.1'],
    errors: ['rate<0.1'],
  },
};

const API_BASE = __ENV.API_BASE || 'http://localhost:8000';

const userIds = [
  'user_001', 'user_002', 'user_003', 'user_004', 'user_005',
  'user_006', 'user_007', 'user_008', 'user_009', 'user_010',
];

export default function () {
  const userId = userIds[Math.floor(Math.random() * userIds.length)];

  const res = http.get(`${API_BASE}/recommend/${userId}?n=10`);
  check(res, {
    'status is 200': (r) => r.status === 200,
    'has recommendations': (r) => {
      try {
        const body = r.json();
        return body.recommendations && body.recommendations.length > 0;
      } catch (e) {
        return false;
      }
    },
  }) || errorRate.add(1);

  sleep(1);

  const expRes = http.get(`${API_BASE}/experiments`);
  check(expRes, {
    'experiments status is 200': (r) => r.status === 200,
  }) || errorRate.add(1);

  sleep(1);
}